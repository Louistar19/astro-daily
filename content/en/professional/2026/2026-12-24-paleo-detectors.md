---
date: 2026-12-24
track: professional
lang: en
source: Astrobites
source_title: "Looking down to look up"
source_author: "Nicki Bond"
source_url: "https://astrobites.org/2026/12/23/looking-down-to-look-up/"
topics: [cosmic-rays, instrumentation, machine-learning]
reading_minutes: 6
---

[English](.) · [中文对照](../../../zh-CN/professional/2026/2026-12-24-paleo-detectors.md)

# [Professional] Looking Down to Look Up: Minerals as Ancient Detectors

> **Bottom line:** Crystals remember cosmic rays for millions of years. A new pipeline teaches machines to read those memories.

## The question
Want to observe cosmic rays for a million years? Don't wait — let minerals do it. When an energetic particle enters a crystal lattice, it can permanently displace an atom, leaving a damage track about a tenth of a hair's width. Comparing minerals of different ages could reveal how the cosmic-ray flux changed over geological time. These are paleo-detectors.

## Data & method
Galelli et al. (submitted to JINST, open access) built an end-to-end pipeline, calibrated on obsidian from Monte Arci, Sardinia. Slow neutrons fissioned uranium-235 inside the obsidian to make known tracks; etching then revealed them under the microscope. A two-step machine-learning system, OptimusPrimus, learned to find tracks from 59 images with 2,623 human annotations: step one favours recall, step two removes false positives, lifting precision to 0.814 — about eight in ten finds are real.

## Key results
- The recovered track-length distribution matches expert annotation.
- The workflow is "mineral-agnostic": retrain the networks, keep the pipeline.
- Next target: halite (salt) crystals, bombarded by cosmic rays for millions of years — with a new dry plasma-etching protocol, since salt dissolves in water.

## Limitations
Long, steep tracks are easier to detect (selection bias), and tiny tracks blur into surface flaws. The cosmic-ray measurement itself is still ahead; this paper builds the reader, not yet the reading.

## Figure
![Diagram of a cosmic-ray track through a crystal lattice](../../../../assets/images/2026/2026-12-24-paleo-detector.svg)
> Figure: A track a tenth of a hair wide, kept for millions of years (drawn by us).

## Words to know
| English | Simple English definition | 中文 |
|---|---|---|
| paleo-detector | mineral recording particle tracks over geological time | 古探测器 |
| cosmic-ray flux | rate of cosmic rays arriving | 宇宙线流量 |
| crystal lattice | regular atomic grid in a crystal | 晶格 |
| fission track | damage trail from nuclear fission | 裂变径迹 |
| etching | chemically revealing surface features | 蚀刻 |
| false positive | wrongly identified track | 假阳性 |
| recall / precision | found-all vs found-right measures | 召回率 / 精确率 |
| halite | rock salt | 石盐 |

## Further reading (unlimited, layered)
### Source & paper
- [Astrobites original](https://astrobites.org/2026/12/23/looking-down-to-look-up/) — the digest this guide adapts (EN)
- [Galelli et al., arXiv:2610.17008](https://arxiv.org/abs/2610.17008) — the pipeline paper (EN, 🔵 professional)
### Background
- [Cosmic ray (Wikipedia)](https://en.wikipedia.org/wiki/Cosmic_ray) — what is being recorded (🟢 beginner)

---
Adapted from the Astrobites article "Looking down to look up" by
Nicki Bond (link above), published under CC BY-NC 4.0. This is a
non-commercial English reading guide with changes.
