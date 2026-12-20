#!/usr/bin/env python3
"""Generate an original log-scale comparison diagram as SVG (stdlib only).

Example:
    python3 scripts/visuals/make_scale_diagram.py \
        --title "大小对比" \
        --item "地球:12742" --item "木星:139820" --item "太阳:1392700" \
        --unit km --out assets/images/2026/2026-12-21-scale-example.svg

Values are diameters in the given unit; bars use a log10 scale so objects
spanning orders of magnitude stay readable. The output is an original
drawing: safe to publish in the repo and in videos.
"""

from __future__ import annotations

import argparse
import html
import math
from pathlib import Path

PALETTE = ["#4da3ff", "#ffb454", "#7ee0a3", "#ff7a93", "#c39bff", "#5ad1d1"]


def render(title: str, items: list[tuple[str, float]], unit: str) -> str:
    width, row_h, pad = 880, 64, 28
    height = pad * 2 + 44 + row_h * len(items)
    label_w, bar_max = 170, width - 170 - 190
    logs = [math.log10(v) for _, v in items]
    lo, hi = min(logs), max(logs)
    span = (hi - lo) or 1.0

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#0b1026"/>',
        f'<text x="{pad}" y="{pad + 24}" font-size="26" fill="#f2f5ff" '
        f'font-weight="bold">{html.escape(title)}</text>',
        f'<text x="{pad}" y="{pad + 46}" font-size="14" fill="#9fb2d8">'
        f'对数标尺 · 单位：{html.escape(unit)} · 自绘示意图</text>',
    ]
    y = pad + 44
    for i, ((name, value), log_v) in enumerate(zip(items, logs)):
        bar_w = 60 + (log_v - lo) / span * (bar_max - 60)
        color = PALETTE[i % len(PALETTE)]
        cy = y + row_h // 2
        parts += [
            f'<text x="{pad}" y="{cy + 6}" font-size="18" fill="#f2f5ff">'
            f'{html.escape(name)}</text>',
            f'<rect x="{label_w}" y="{cy - 14}" width="{bar_w:.0f}" height="28" '
            f'rx="6" fill="{color}"/>',
            f'<text x="{label_w + bar_w + 12:.0f}" y="{cy + 6}" font-size="16" '
            f'fill="#c9d6f2">{value:,.0f} {html.escape(unit)}</text>',
        ]
        y += row_h
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title", required=True)
    parser.add_argument("--item", action="append", required=True,
                        help="名称:数值，可重复")
    parser.add_argument("--unit", default="km")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    items = []
    for raw in args.item:
        name, _, value = raw.rpartition(":")
        items.append((name.strip(), float(value)))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(args.title, items, args.unit), encoding="utf-8")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
