# PulseCanvas website

The website for [PulseCanvas](https://pulsecanvas.app), an iPhone, iPad and Apple Watch app that turns what Apple Watch already records into an hour-by-hour picture of strain and recovery.

- **Static site, no dependencies:** `build.py` (Python standard library) turns `site.json`, `templates/`, `content/` and `static/` into `dist/`.
- **Hosting:** GitHub Pages via `.github/workflows/deploy.yml`, on every push and daily at 12:00 UTC (posts dated in the future go live on their date). IndexNow is pinged after each deploy.
- **Analytics:** Umami Cloud (no cookies, no personal data), loaded only once a website ID is set and only on the live domain.
- **Content:** articles in `content/posts/`, each checked against its sources by an independent editor before it can publish. Pages (privacy, support, press, about) in `content/pages/`.

```bash
python3 build.py --preview && python3 scripts/check.py --preview
python3 -m http.server 8787 -d dist     # http://127.0.0.1:8787
```

Rules for contributors and AI sessions: [CLAUDE.md](CLAUDE.md).

PulseCanvas is a wellness app, not a medical device. Apple, Apple Watch, iPhone and iPad are trademarks of Apple Inc.
