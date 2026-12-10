---
name: write-post
description: Write one PulseCanvas blog post end to end: brief (seo-researcher), draft (blog-writer), independent check (fresh health-editor, up to 3 rounds), build and checks. Use when asked for a specific article, e.g. "write a post about resting heart rate by age".
---

# One post, end to end

1. Read `CLAUDE.md` and `marketing/plan.md`. Pick a publish date at least 7 days ahead on a weekday from `plan.md`, not already taken in `content/posts/`.
2. Run `seo-researcher` for this one topic and date → a brief in `marketing/briefs/`.
3. Run `blog-writer` with the brief → `content/posts/<date>_<slug>.md`.
4. Run a fresh `health-editor`. On FIX, apply the must-fix items and run another fresh one (at most 3 rounds; then leave it as `status: draft` and say why).
5. `python3 build.py --preview && python3 scripts/check.py --preview`, then look at the post in a browser (`python3 -m http.server 8787 -d dist`).
6. Commit in both repos (see `CLAUDE.md` Git). Push only if the user asked to publish.
7. Reply with the title, URL, publish date and the editor's verdict.
