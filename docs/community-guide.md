# Community: a daily reading ritual, worldwide

Astro Daily is not only a reading archive. It is a place where readers
around the world read the same sky on the same day, check in, and talk.

## The shape: one trunk, three branches

```
astro-daily/
├── content/en/            ← trunk: English mainline for global readers
│   ├── professional/         (Astrobites track)
│   └── popular/              (APOD track)
├── content/zh-CN/         ← language branch: Chinese companion
│                             (future: ja/, es/, … community language packs)
├── community/             ← ritual branch: daily check-ins & discussion
└── video/                 ← visual branch: popular-track videos
```

"Branch" here means a **track in the directory tree**, not a git branch.
Git branches are for code in progress: content on a branch is invisible
to casual readers, cannot be linked side-by-side, and merges painfully.
Directories keep every language and track one click apart on `main`.

## Daily check-in ritual

One GitHub Discussion thread per day in the **Daily Check-in** category.
The check-in is a **diary page, not a form to pass**: every field is
optional, and even an empty check-in counts — you were here.

The form in `.github/DISCUSSION_TEMPLATE/daily-check-in.yml` offers:

- **Diary header** — date, place, **weather & sky**, **mood**,
  track, reading language
- **One new word** — term + what it means to you now
- **Today's diary** — one big open field: retelling, questions,
  a loved sentence, a connection to your life, anything at all

Watch the same day light up across time zones: clear in Nanjing,
raining in Berlin, Orion rising over the Atacama.

Rules of the ritual:

- English is the shared language; your own language is always welcome.
- No streak shaming, no required fields. Missed a day? The sky waited.
  Just check in today — a footprint is enough.
- Link images, don't upload copyrighted ones (see COPYRIGHT.md):
  APOD red-status images stay as links even in discussion posts.
- Correct kindly, cite sources, assume curiosity.

## Discussion categories to create (repo Settings → Discussions)

| Category | Slug | Format | Purpose |
|---|---|---|---|
| Daily Check-in | `daily-check-in` | Open-ended | one thread per day, form-guided |
| Professional Track | `professional-track` | Q&A | paper questions, methods, results |
| Popular Track | `popular-track` | Open-ended | APOD wonder, analogies, questions |
| Vocabulary | `vocabulary` | Q&A | terms, translations, usage |
| Show Your Visualization | `show-your-visualization` | Open-ended | reader-made diagrams & videos |
| Announcements | `announcements` | Announcement | maintainers only |

The template filename must match the category slug, or the form will not
appear. Enable Discussions after creating the repository, then create
the categories above.

## Optional: permanent reading logs

Discussions are the social layer. Readers who want a permanent record
may keep a monthly log by pull request:

```
community/checkins/<github-username>/2026-12.md
```

Diary-style, all optional: date, weather, mood, and as much or as
little writing as the day gave you. Monthly, maintainers may
summarize participation (countries, words collected, questions answered)
in `community/` — a small constellation map of who read together.

## Moderation & care

- Follow [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md).
- Spam, harassment, and copyrighted uploads are removed.
- Language-pack contributions are reviewed by a maintainer who reads
  that language; unreviewed packs are marked as drafts.
