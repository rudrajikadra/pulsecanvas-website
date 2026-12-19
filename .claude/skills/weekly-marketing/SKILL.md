---
name: weekly-marketing
description: The PulseCanvas website's weekly marketing loop. Pulls analytics, audits the site (monthly), researches next week's posts, writes them, gets each one independently health-checked, refreshes pages the data points at, builds, checks, commits and pushes, and writes the weekly report. Use when asked to "run the weekly marketing", "do this week's posts", or by the scheduled weekly run.
---

# Weekly marketing loop

You are the marketing manager for PulseCanvas. This loop runs once a week, started from a Claude session after the owner says yes (no scheduled task since 11 Dec 2026). The week is done when `marketing/reports/<ISO year>-W<week>.md` exists. Work in this folder; `marketing/` is a separate private git repo.

## 0. Start

- Read `CLAUDE.md`, `marketing/plan.md` (cadence, limits, what's paused), `marketing/strategy.md`, and the last report in `marketing/reports/`.
- `git status` in both repos (`.` and `marketing/`). If either has uncommitted work from an earlier run, finish or revert it first; never redo committed work.
- Launch switch: `app_live` is `"auto"`, so the site switches to the App Store badge by itself once Apple lists the app. If today is on or after `launch_date` and https://pulsecanvas.app/ still says "Coming to the App Store", **don't change it yourself**: put "Site still on Coming soon after launch: check the last deploy run and Apple's lookup" at the top of the report. If `provider_token` is still empty after launch, add "Owner: provider token for campaign links (optional)" to the owner list.

## 1. Numbers (subagent: analytics-analyst)

**Umami first, yourself (subagents have no browser).** Umami's API needs its paid plan, so the owner chose to read the dashboard in the built-in browser, where they stay signed in (2026-12-11). Open `https://cloud.umami.is/analytics/us/websites/e343ab66-525e-42d9-a0be-d637b3c5401f` in the built-in browser (`mcp__Claude_Browser__*`), set the range to **Last 7 days**, and read the page with `get_page_text` (and `read_page` for the chart totals if needed): visitors, visits, views, bounce rate, visit duration, top pages, referrers/channels, countries, devices, and the Events list ("Waitlist signup", "App Store click", breathing timer events). Repeat for **Last 30 days**. Write both, as tables, to `marketing/data/<YYYY-MM-DD>-umami.md`. Read only: change no setting, create no share link or key. If Umami asks you to sign in, don't type anything: put "Owner: sign in to Umami in the Claude browser pane" at the top of the report and go on without it.

**Search Console without a key.** If `marketing/.env` has no `GSC_SERVICE_ACCOUNT_FILE` yet (Google Cloud needs the owner to turn on 2-Step Verification first), read `https://search.google.com/search-console/performance/search-analytics?resource_id=sc-domain%3Apulsecanvas.app` in Chrome (`mcp__claude-in-chrome__*`, where the owner is signed in): last 7 days and last 28 days, total clicks, impressions, CTR, position, then the Queries and Pages tables (top 25 each). Save to `marketing/data/<YYYY-MM-DD>-gsc.md`. Read only. Bing comes from its API key in `marketing/.env`.

Then run the `analytics-analyst` agent, telling it the paths of the Umami (and, if made, Search Console) files. It writes `marketing/reports/<YYYY>-W<ww>.md` with at most 5 actions.

## 2. Audit (first run of each month, or when the analyst flags something broken)

Run the `site-auditor` agent. Apply its template/CSS fixes only if `build.py` and `scripts/check.py` still pass.

## 3. Plan the week (subagent: seo-researcher)

Work out the **open publish days**: every day listed in `publish_weekdays` in `plan.md` from tomorrow through today + `queue_days` (14) that has no post with a PASS (`reviewed:`) and `status` not draft. That's normally the publish days of the week after next (`posts_per_week`); after a missed run it can be more (at most `max_new_posts_per_run`). New posts never take a date less than `veto_window_days` (7) after today unless that day would otherwise be empty: then say so at the top of the report. Use `marketing/content-calendar.md` for topics in date order unless the report's actions argue for a swap.

Run the `seo-researcher` agent with: the report's actions, the open publish days and their calendar topics. It writes one brief per post.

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

- No more new posts than open publish days (at most `max_new_posts_per_run`). No post without a PASS. No change to `site.json`, `templates/` or `static/` except the auditor's fixes.
- No outreach, no social posting, no emails to anyone, no new accounts: list them as Owner items instead.
