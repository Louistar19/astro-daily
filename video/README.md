# Video branch — the popular track, visualized

Short visual explainers grown from the popular (APOD) track:
60–90 second vertical videos, one concept each, with original
concept diagrams and animation. Workflow: `docs/video-workflow.md`.

## Layout

```
video/
├── scripts/en/        English narration scripts
├── scripts/zh-CN/     Chinese narration scripts
├── storyboards/       shot lists & visual plans
├── subtitles/         .srt per language (en, zh-CN, …)
├── assets-credits/    per-episode music/font/voice/image licenses
└── published.md       index of published episodes (platform links)
```

## What lives here vs. on video platforms

The repo stores **scripts, storyboards, subtitles, thumbnails, and
links** — the reproducible recipe. Finished video files are published
on video platforms (YouTube, Bilibili, …) and indexed in
`published.md`; large binaries do not belong in git history.

## Rights reminder

- Green-status APOD images may appear; red-status images never do —
  an original concept diagram carries the visual, description links
  the original. See COPYRIGHT.md.
- No monetization while using CC BY-NC adapted material, unless
  separately licensed.
- Every episode records its asset licenses in `assets-credits/`.
