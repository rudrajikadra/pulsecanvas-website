# CLAUDE.md — PulseCanvas website and marketing

Rules for every Claude Code session in this folder. This is the **marketing website** for the PulseCanvas iOS app (the app lives in `../PulseCanvas`, a separate private repo; never edit it from here, and never copy website files into it).

## What lives where

| Path | What | Git |
|---|---|---|
| `build.py`, `site.json`, `templates/`, `static/`, `content/` | the site: a standard-library Python builder (same approach as the BioMap site) | this repo, **public** (GitHub Pages) |
| `scripts/check.py` | checks the built site: links, titles, alt text, banned health words, owner placeholders | public |
| `scripts/analytics.py` | pulls Umami, Google Search Console and Bing numbers into `marketing/data/` | public (no secrets in it) |
| `.claude/agents/`, `.claude/skills/` | the marketing team: analyst, SEO researcher, writer, health editor, site auditor; the weekly loop | public |
| `marketing/` | strategy, keyword map, calendar, briefs, reviews, analytics data and weekly reports | **its own private repo**, ignored by this one |

Anything in this repo is public. Secrets (API keys, the Search Console service account) live only in `marketing/.env` and are never committed anywhere.

## Build, check, preview

```bash
python3 build.py --preview && python3 scripts/check.py --preview   # everything, drafts and future posts too
python3 -m http.server 8787 -d dist                                 # then open http://127.0.0.1:8787
python3 build.py && python3 scripts/check.py                       # what CI runs before deploying
```

Pushing to `main` deploys. The workflow also runs daily at 12:00 UTC, so a post dated in the future goes live on its date.

## Launch state (`site.json`)

- `app_live: "auto"` (owner, 2026-12-17; D-156 in the app repo): the site switches itself when the app is released (2 February 2027, 11:00 UTC). Before `launch_date` the build makes no network call and shows no App Store badge and no Smart App Banner; calls to action are the waitlist or "Coming to the App Store on …". From `launch_date`, every build asks Apple's public lookup (`itunes.apple.com/lookup?id=<app_id>`, by numeric ID, never by name) and goes live only if the answer has this `app_id` and `bundle_id`: then every call to action becomes the App Store badge and the Smart App Banner turns on. "Not listed yet" keeps Coming soon; if Apple can't be reached the build fails, so the deployed site stays as it was. The workflow rebuilds at 11:05 and 11:35 UTC on 2 February besides the daily 12:00. `true`/`false` force it; `build.py --app-live on|off` previews either state locally. `provider_token` is optional: once set (App Store Connect › Analytics › campaign links), badge links carry `ct=website`.
- `owner.*` values (legal name, country, support email, effective date) must be filled before a publishable build; until then `build.py` without `--preview` refuses.
- `launch_date` drives every "Coming on …" line, including `{{launch}}` and `{{app_line}}` in posts.

## Content rules (from the app's spec §1, §11, §17; they apply to every page and post)

- **Wellness, not medical.** Never diagnose, never say what someone's numbers mean for their health, never claim to detect, treat or prevent anything. "If a number worries you, talk to a doctor." Scores are "PulseCanvas estimates".
- **Banned:** "cortisol", "blood pressure", "HealthKit" (say "Apple Health" or "the Health app"), "clinically proven", "medical-grade", "guaranteed", "detects illness". `scripts/check.py` enforces these.
- **Apple names:** "Apple Watch" and "iPhone" with no "the", no plurals, no possessives ("your Watch" is fine). Apple's trademarks are named, never imitated; no Activity-ring look-alike imagery (never three concentric rings).
- **Calm, plain, second person.** Short sentences. "Strain", "reserve", "your usual". No fear, no hype, no exclamation marks.
- **Heart red (`#D8404F`)** only marks heart things (the heartbeat strip), never warnings or text.
- **Missing data** is "No data from your Watch", never 0.
- **Accurate app claims only.** Every claim about PulseCanvas must match the app (`marketing/app-facts.md`, which cites the app repo). Don't promise features that aren't built. Prices are never quoted (they differ by storefront).

## Health content standard (YMYL)

Health is "Your Money or Your Life" content: Google holds it to the highest bar, and so do we.

1. **Sources:** every post lists at least 2 sources; prefer peer-reviewed papers (PubMed Central), medical organisations (NHS, Mayo Clinic, Cleveland Clinic, AHA, NIH/MedlinePlus) and Apple's own support and developer pages. No blogs, no competitor marketing pages, no AI summaries as sources.
2. **Every factual sentence** can be traced to a listed source or is common knowledge. Numbers (ranges, study sizes, percentages) always come from a source.
3. **Say how strong the evidence is**: "a small study", "a review found", "promising, not settled".
4. **Independent check before publishing:** the `health-editor` agent, run fresh, verifies a post against its sources and the rules here. Only a PASS sets `reviewed:` in the front matter; `build.py` never publishes a post without it.
5. **Honest authorship:** posts are by the named maker (`site.json` owner.maker_name) or "the PulseCanvas team". Never invent experts, credentials, reviewers or testimonials. The About page says AI tools help with drafting.
6. **No scaled content.** Each post must add something a reader can't get from the first five results: a clearer explanation, a worked example, an Apple-Watch-specific how-to, a table, or a tool. If it doesn't, don't publish it.

## Post format

`content/posts/YYYY-MM-DD_slug.md` (the date is the publish day; slug = URL). Front matter keys are documented at the top of `build.py`. Start with a `::: answer` box that answers the title's question in 2–3 sentences (it's what AI answers and featured snippets lift). Use `##` headings phrased the way people search. Link 2–4 related posts and the breathing timer where it fits. End with `{{app_line}}`. Hero images come from `static/img/shots/` (App Store screenshots with sample data) and need specific alt text.

## Weekly loop

`/weekly-marketing` (skill in `.claude/skills/weekly-marketing/`) runs analytics → audit → research → write → health check → build → commit, and writes a report to `marketing/reports/`. Cadence and limits are in `marketing/plan.md`. New posts are dated at least 7 days ahead, so the owner can veto anything in the week before it goes live.

## Git

- Public repo: `content(blog): …`, `feat(site): …`, `fix(site): …`, `chore: …`. Private repo (`marketing/`): `report: …`, `research: …`, `plan: …`.
- Commit messages end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` (the model actually running).
- Never force-push. Push only to the `origin` of each repo (`git remote -v` first).
