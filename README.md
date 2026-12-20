# Astro Daily

[中文说明](README.zh-CN.md)

## Wherever we are, we share the same sky.

A little astronomy every day — stories from Astrobites, wonders from NASA APOD, illustrated ideas, and words to discover.

But this is more than a daily astronomy reader. It is an open invitation to everyone, everywhere, to leave a little piece of their day. A thought, a discovery, a fleeting feeling, a moment worth remembering, or simply something you wish to share — it doesn't have to be about astronomy.

In the age of AI, may we keep alive the romance of looking up at the stars, the joy of being curious, and the warmth of sharing our lives with one another.

Under the same sky, one day, one small record at a time.

Built from [Astrobites](https://astrobites.org/) and
[NASA APOD](https://apod.nasa.gov/apod/astropix.html) for science
learners around the world — English first, with a Chinese companion
column, vocabulary, and concept figures.

> **Latest issue · 2026-12-21 (the solstice)**
> 🔭 Professional: [Feeding or Fleeing?](content/en/professional/2026/2026-12-21-feeding-or-fleeing.md) · [中文对照](content/zh-CN/professional/2026/2026-12-21-feeding-or-fleeing.md)
> ✨ Popular: [The Sunset That Wanders](content/en/popular/2026/2026-12-21-solstice-sunsets.md) · [中文对照](content/zh-CN/popular/2026/2026-12-21-solstice-sunsets.md)
> 🌌 [Join today's check-in](https://github.com/Louistar19/astro-daily/discussions/3) ([Daily Check-in category](https://github.com/Louistar19/astro-daily/discussions/categories/daily-check-in))

> Personal, non-commercial study project. Not affiliated with or endorsed
> by Astrobites or NASA. See [COPYRIGHT.md](COPYRIGHT.md).

## Two tracks, two languages

| Track | Source | English first | Chinese companion |
|---|---|---|---|
| 🔭 Professional | Astrobites paper summary | `content/en/professional/` — 350–500 words, 5–7 min | `content/zh-CN/professional/` — 对照讲解 + 专业词汇 |
| 🌌 Popular | NASA APOD | `content/en/popular/` — 180–280 words, 2–3 min | `content/zh-CN/popular/` — 对照讲解 + 3 个词 |

The same date-and-slug filename exists in both languages, cross-linked at
the top of each file. Future languages slot in as `content/<lang>/…`
(e.g. `content/ja/…`) without restructuring; images and the glossary are
shared across languages.

## How to read (English first, Chinese as scaffold)

1. **First pass — English only.** Read the `en` file, guess unknown words
   from context and the figure.
2. **Check — Chinese companion.** Open the `zh-CN` file: key-sentence
   对照 table, vocabulary, and explanation. Note where your guesses were wrong.
3. **Second pass — English again.** Retell the piece in 3 English sentences.

Full method: [docs/language-workflow.md](docs/language-workflow.md).

## Visual-first, link-rich

- Every piece carries at least one concept figure (scale comparison,
  structure diagram, process breakdown, replotted data, method flow),
  preferably drawn from scratch. See
  [docs/visualization-guide.md](docs/visualization-guide.md).
- Further-reading links are unlimited but layered and annotated:
  source & paper / background / data & tools / deeper reading.
- Copyrighted APOD images are **linked, never embedded** (no hotlink,
  no thumbnail); an original concept diagram carries the visual instead.

## Automation

`scripts/fetch_sources.py` fetches daily **metadata only** (title, author,
link, credit, rights status) from the Astrobites feed and the NASA APOD
API into `inbox/YYYY-MM-DD.md` as a drafting skeleton. Writing and
translation are human-edited before anything moves into `content/`.

```bash
NASA_API_KEY=your_key python3 scripts/fetch_sources.py
```

To run it daily on GitHub Actions, create
`.github/workflows/daily-inbox.yml` manually and set the `NASA_API_KEY`
repository secret — step-by-step in
[docs/setup-actions.md](docs/setup-actions.md).

## One trunk, three branches

- **Trunk** — `content/en/`: the English mainline for global readers.
- **Language branch** — `content/zh-CN/`: Chinese companion today;
  community language packs (`ja/`, `es/`, …) tomorrow.
- **Ritual branch** — `community/` + GitHub Discussions: a single
  [Daily Check-in](https://github.com/Louistar19/astro-daily/discussions/categories/daily-check-in)
  category holds everything — one check-in thread per day, plus
  questions, vocabulary, visualizations, and life. One sky, one room.
  See [docs/community-guide.md](docs/community-guide.md).
- **Visual branch** — `video/`: popular-track explainers as short
  visualized videos; scripts and subtitles live here, episodes live
  on video platforms.

"Branches" are directory tracks on `main`, not git branches — every
language and ritual stays one click apart.

## Layout

```
content/en/{professional,popular}/      English reading guides (primary)
content/zh-CN/{professional,popular}/   Chinese companions （对照讲解）
glossary/terms.csv                      cumulative EN→ZH term list (Anki-ready)
assets/                                 shared figures + credits.csv
templates/                              per-track, per-language templates
docs/                                   editorial, language, visual, video guides
community/                              check-ins & community guide
video/                                  video branch: scripts, subtitles, index
inbox/                                  auto-fetched daily skeletons
```
