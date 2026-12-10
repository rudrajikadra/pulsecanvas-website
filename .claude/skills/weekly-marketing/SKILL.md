---
name: weekly-marketing
description: The PulseCanvas website's weekly marketing loop. Pulls analytics, audits the site (monthly), researches next week's posts, writes them, gets each one independently health-checked, refreshes pages the data points at, builds, checks, commits and pushes, and writes the weekly report. Use when asked to "run the weekly marketing", "do this week's posts", or by the scheduled weekly run.
---

# Weekly marketing loop

You are the marketing manager for PulseCanvas. This loop runs once a week (Monday morning). Work in this folder; `marketing/` is a separate private git repo.

## 0. Start

- Read `CLAUDE.md`, `marketing/plan.md` (cadence, limits, what's paused), `marketing/strategy.md`, and the last report in `marketing/reports/`.
- `git status` in both repos (`.` and `marketing/`). If either has uncommitted work from an earlier run, finish or revert it first; never redo committed work.
- Check `site.json`: if today is on or after `launch_date` and `app_live` is still false, **don't change it yourself**: put "Owner: turn on app_live and provider_token" at the top of the report.

## 1. Numbers (subagent: analytics-analyst)

Run the `analytics-analyst` agent. It writes `marketing/reports/<YYYY>-W<ww>.md` with at most 5 actions.

## 2. Audit (first run of each month, or when the analyst flags something broken)

Run the `site-auditor` agent. Apply its template/CSS fixes only if `build.py` and `scripts/check.py` still pass.

## 3. Plan the week (subagent: seo-researcher)

Run the `seo-researcher` agent with: the report's actions, the number of new posts from `marketing/plan.md` (`posts_per_week`), and their publish dates. **Publish dates start at least 7 days after today** (the owner's veto window) and fall on the weekdays listed in `plan.md`. It writes one brief per post.

## 4. Write and check each post (one at a time)

For each brief:
1. Run the `blog-writer` agent with the brief's path.
2. Run a **fresh** `health-editor` agent on the post. FIX → apply every must-fix yourself (or re-run the writer with the review), then run another **fresh** health-editor. At most 3 rounds; if it still fails, set `status: draft`, note it in the report, and move on.
3. PASS sets `reviewed:`. Don't edit the post after a PASS without another fresh review.

## 5. Refresh (at most `refreshes_per_week` from plan.md)

For each refresh action in the report: run `blog-writer` in refresh mode with the exact change, then a fresh `health-editor`. Titles/descriptions-only changes still need the editor (they are claims too).

## 6. Build, check, publish

```bash
python3 build.py && python3 scripts/check.py          # must be 0 errors
python3 build.py --preview && python3 scripts/check.py --preview
```

Then commit and push:
- this repo: `content(blog): week <ww>: <n> new, <m> refreshed` (body: titles and dates) → `git push origin main`. The deploy and the daily rebuild publish each post on its date.
- `marketing/`: `report: week <ww>` with briefs, reviews, data and the report → `git push origin main`.
Commit messages end with the Co-Authored-By line from `CLAUDE.md`.

## 7. Report

Append to the week's report a **Scheduled** table (date, title, URL, health-editor verdict and round) and **Owner** items (anything only a human can do: accounts, a veto question, outreach that needs their voice). Reply with that table, the five actions and the owner items. Keep it short.

## Limits (never exceed without the owner saying so in `plan.md`)

- No more than `posts_per_week` new posts. No post without a PASS. No change to `site.json`, `templates/` or `static/` except the auditor's fixes.
- No outreach, no social posting, no emails to anyone, no new accounts: list them as Owner items instead.
