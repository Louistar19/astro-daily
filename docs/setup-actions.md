# Setup notes (one-time, after bootstrap)

The bootstrap workflow cannot install `.github/workflows/daily-inbox.yml`
(GitHub Actions tokens may not create workflow files). To enable the
daily metadata fetch, create that file manually with this content and
add a `NASA_API_KEY` repository secret (Settings → Secrets and
variables → Actions):

```yaml
name: Daily inbox draft

on:
  schedule:
    - cron: "0 14 * * *"
  workflow_dispatch:

permissions:
  contents: write

jobs:
  fetch:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Fetch Astrobites + APOD metadata
        env:
          NASA_API_KEY: ${{ secrets.NASA_API_KEY }}
        run: python3 scripts/fetch_sources.py
      - name: Commit inbox draft if changed
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add inbox/
          if git diff --cached --quiet; then
            echo "No new inbox draft."
          else
            git commit -m "inbox: daily source metadata $(date -u +%F)"
            git push
          fi
```

Also enable Discussions (Settings → General → Features → Discussions)
and create the single Daily Check-in category (see `docs/community-guide.md`).
The leftover `.github/workflows/bootstrap.yml` can be deleted anytime;
it only runs when edited or manually dispatched.
