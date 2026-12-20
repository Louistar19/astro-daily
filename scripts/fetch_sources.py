#!/usr/bin/env python3
"""Fetch daily source *metadata* for the dual-track astronomy reader.

Design constraints (see COPYRIGHT.md):
- Astrobites: CC BY-NC 4.0 -> we may adapt with attribution, non-commercial.
  This script only records title/author/link; it never copies article body.
- NASA APOD: image rights vary per day. This script never downloads images
  and never copies the explanation text. It records the credit/copyright
  field and flags a traffic-light status for human review.

Usage:
    NASA_API_KEY=xxxx python3 scripts/fetch_sources.py [--date YYYY-MM-DD]
    python3 scripts/fetch_sources.py          # falls back to DEMO_KEY
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ASTROBITES_FEED = "https://astrobites.org/feed/"
APOD_API = "https://api.nasa.gov/planetary/apod"
USER_AGENT = "astro-daily/0.1 (personal non-commercial study repo)"
DC_NS = {"dc": "http://purl.org/dc/elements/1.1/"}


def http_get(url: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/rss+xml, application/json, text/xml;q=0.9, */*;q=0.5",
        },
    )
    last_exc: Exception | None = None
    for attempt in range(2):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.read()
        except Exception as exc:  # transient 5xx / rate limits: back off briefly
            last_exc = exc
            if attempt < 1:
                time.sleep(2 * (attempt + 1))
    raise last_exc  # type: ignore[misc]


def fetch_astrobites_wp_api(limit: int = 3) -> list[dict]:
    """Fallback: WordPress REST API (metadata fields only, no body text)."""
    query = urllib.parse.urlencode({"per_page": limit, "_embed": "author"})
    posts = json.loads(http_get(f"https://astrobites.org/wp-json/wp/v2/posts?{query}"))
    items = []
    for post in posts:
        title = re.sub(r"<[^>]+>", "", post.get("title", {}).get("rendered", ""))
        authors = post.get("_embedded", {}).get("author", [])
        items.append(
            {
                "title": html.unescape(title).strip(),
                "link": post.get("link", ""),
                "pub_date": post.get("date", ""),
                "author": authors[0].get("name", "") if authors else "",
                "categories": [],
            }
        )
    return items


def fetch_astrobites(limit: int = 3) -> list[dict]:
    try:
        return fetch_astrobites_rss(limit)
    except Exception:
        return fetch_astrobites_wp_api(limit)


def fetch_astrobites_rss(limit: int = 3) -> list[dict]:
    root = ET.fromstring(http_get(ASTROBITES_FEED))
    items = []
    for item in root.findall(".//item")[:limit]:
        def text(tag: str) -> str:
            el = item.find(tag)
            return (el.text or "").strip() if el is not None and el.text else ""

        creator = item.find("dc:creator", DC_NS)
        items.append(
            {
                "title": text("title"),
                "link": text("link"),
                "pub_date": text("pubDate"),
                "author": (creator.text or "").strip() if creator is not None else "",
                "categories": [
                    (c.text or "").strip() for c in item.findall("category") if c.text
                ],
            }
        )
    return items


def fetch_apod(date: str, api_key: str) -> dict:
    query = urllib.parse.urlencode({"api_key": api_key, "date": date})
    data = json.loads(http_get(f"{APOD_API}?{query}"))
    # Intentionally drop `explanation`, `url`, `hdurl`: link out, don't republish.
    return {
        "date": data.get("date", date),
        "title": data.get("title", ""),
        "media_type": data.get("media_type", ""),
        "copyright": (data.get("copyright") or "").strip(),
    }


def apod_status(copyright_holder: str) -> tuple[str, str]:
    if copyright_holder:
        return (
            "red",
            f"署名含版权方「{copyright_holder}」：默认只放链接、不嵌图、不进视频；"
            "如需使用，先取得书面许可并存档。",
        )
    return (
        "yellow",
        "API 未返回 copyright 字段，通常为公有领域；发布前仍须人工核对 APOD 页面署名行，"
        "确认仅为 NASA/其任务团队后方可标为 green 并嵌图。",
    )


def render_inbox(date: str, astrobites: list[dict], apod: dict) -> str:
    if apod["title"]:
        status, note = apod_status(apod["copyright"])
    else:
        status, note = "unknown", "APOD 抓取失败，版权状态未知；重试成功并核对署名前不要嵌图。"
    lines = [
        f"# Inbox 草稿骨架 · {date}",
        "",
        "> 自动抓取的仅为元数据。讲解、翻译、词汇需人工填写并审校后，",
        "> 再按 templates/ 写英文版与中文对照版，移入 content/en/ 与 content/zh-CN/。",
        "",
        "## 🔭 专业轨候选（Astrobites，CC BY-NC 4.0）",
        "",
    ]
    if astrobites:
        for it in astrobites:
            lines += [
                f"- [ ] **{it['title']}**",
                f"  - 作者：{it['author'] or '（待核对）'}",
                f"  - 原文：{it['link']}",
                f"  - 发布时间：{it['pub_date']}",
                f"  - 分类：{', '.join(it['categories']) or '—'}",
                "  - 提醒：署名作者 + 原文链接 + 注明中文改编；文中图片默认只链接不嵌入。",
            ]
    else:
        lines.append("- （今日未抓到条目，稍后重试或手动查看 Astrobites）")
    lines += [
        "",
        "## 🌌 科普轨（NASA APOD）",
        "",
        f"- 标题：{apod['title']}",
        f"- 日期：{apod['date']}（媒体类型：{apod['media_type']}）",
        f"- APOD 原页：https://apod.nasa.gov/apod/ap{date[2:].replace('-', '')}.html",
        f"- 版权状态：**{status}** — {note}",
        "",
        "## 今日待办",
        "",
        "- [ ] 选定专业轨 1 篇：英文版 templates/professional.en.md + 中文对照 templates/professional.zh-CN.md",
        "- [ ] 科普轨：英文版 templates/popular.en.md + 中文对照 templates/popular.zh-CN.md，核对署名行与红黄绿灯",
        "- [ ] 新词追加到 glossary/terms.csv",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    # APOD rolls over at US Eastern midnight; default to that date so a
    # morning run in Asia does not request a not-yet-published APOD.
    try:
        from zoneinfo import ZoneInfo

        default_date = dt.datetime.now(ZoneInfo("America/New_York")).date().isoformat()
    except Exception:
        default_date = dt.date.today().isoformat()
    parser.add_argument("--date", default=default_date,
                        help="APOD date, YYYY-MM-DD (default: today, US Eastern)")
    parser.add_argument("--astrobites-limit", type=int, default=3)
    parser.add_argument("--out-dir", default=str(Path(__file__).resolve().parent.parent / "inbox"))
    args = parser.parse_args()

    api_key = os.environ.get("NASA_API_KEY", "DEMO_KEY")
    errors = []
    try:
        astrobites = fetch_astrobites(args.astrobites_limit)
    except Exception as exc:  # keep going: APOD half may still succeed
        astrobites, errors = [], errors + [f"Astrobites 抓取失败：{exc}"]
    try:
        apod = fetch_apod(args.date, api_key)
    except Exception as exc:
        apod = {"date": args.date, "title": "", "media_type": "", "copyright": ""}
        errors.append(f"APOD 抓取失败：{exc}")

    out = Path(args.out_dir) / f"{args.date}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_inbox(args.date, astrobites, apod), encoding="utf-8")
    print(f"wrote {out}")
    for err in errors:
        print(err, file=sys.stderr)
    return 1 if len(errors) == 2 else 0


if __name__ == "__main__":
    raise SystemExit(main())
