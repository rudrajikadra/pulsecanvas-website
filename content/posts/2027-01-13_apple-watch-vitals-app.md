---
title: The Vitals app on Apple Watch, explained: what an outlier means, and how to use it as a recovery check on any model with Vitals
seo_title: Apple Watch Vitals app: what an outlier means
description: What the Vitals app on Apple Watch shows on your model, what typical and outlier mean, why it's empty, and how to use it as a morning recovery check.
date: 2027-01-13
status: scheduled
reviewed: 2026-12-19
pillar: apple-watch
hero: /img/shots/04-signals.jpg
hero_alt: PulseCanvas Signals on iPhone with sample data: resting heart rate 56 bpm against a usual of 51 to 55 and wake-up heart rate 58 bpm against 52 to 56, each drawn against a shaded usual range, beside Apple Watch showing a heart rate of 72 bpm.
tags: apple watch vitals app, vitals app outlier, vitals app not showing data, vitals notification, series 11 readiness, recovery, watchOS 27
sources: Apple Support: Track your overnight and daytime vitals with Apple Watch (September 2026) | https://support.apple.com/en-us/120142
  Apple Support: Track your vitals on Apple Watch (watchOS 27 user guide) | https://support.apple.com/guide/watch/apd15aa7ed96/watchos
  Apple Support: Understand your readiness score on Apple Watch (October 2026) | https://support.apple.com/en-us/128112
  Apple Support: Readiness on Apple Watch (watchOS 27 user guide) | https://support.apple.com/guide/watch/readiness-flx4gnzby346/watchos
  Apple Newsroom: Apple advances health and fitness capabilities using Apple Intelligence (September 2026) | https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/
  Apple Newsroom: watchOS 26 delivers more personalized ways to stay active and connected (June 2025) | https://www.apple.com/newsroom/2025/06/watchos-26-delivers-more-personalized-ways-to-stay-active-and-connected/
  Apple Newsroom: Apple introduces Apple Watch SE 3 (September 2025) | https://www.apple.com/newsroom/2025/09/apple-introduces-apple-watch-se-3/
  Apple: Apple Watch SE 3 tech specs | https://www.apple.com/apple-watch-se-3/specs/
  Apple Support: Use Low Power Mode on your Apple Watch | https://support.apple.com/108320
  Apple Support: Track your sleep on Apple Watch and use Sleep on iPhone | https://support.apple.com/en-us/108906
  Apple Support: Get the most accurate measurements using your Apple Watch | https://support.apple.com/105002
  Apple Support: View your sleep score on Apple Watch | https://support.apple.com/guide/watch/view-your-sleep-score-apded441a669/watchos
  Apple Support: Track your training load on Apple Watch | https://support.apple.com/guide/watch/track-your-training-load-apde4c07a6cf/watchos
  Apple Newsroom: watchOS 11 brings powerful health and fitness insights (June 2024) | https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/
  Apple Newsroom: The redesigned Apple Health app is now available (December 2026) | https://www.apple.com/newsroom/2026/12/the-redesigned-apple-health-app-is-now-available/
---

::: answer
**In short:** the Vitals app checks a few things your Apple Watch measures while you sleep, such as heart rate, respiratory rate and wrist temperature, against your own typical range, which it learns once you've worn your Watch to bed for 7 nights. A reading outside that range is an outlier, and if two or more are outside it on the same night, your Watch lets you know the next morning. It's a nudge to notice what changed, not a diagnosis, and it works on models that don't have Readiness.
:::

## What does the Vitals app on Apple Watch do?

While you sleep, your Watch estimates a handful of metrics, and Vitals sets a typical range for each one from your own nights. Each morning it shows how last night compared.

Apple lists five overnight metrics: heart rate, respiratory rate, blood oxygen, wrist temperature and sleep duration. On Apple Watch Series 12 and Apple Watch Ultra 4, heart rate variability (HRV) takes the place of sleep duration, and there's a second, daytime view with resting heart rate and HRV. Apple says daytime vitals are available only on those two models.

Apple is clear about what Vitals is for: "Vitals app measurements are not intended for medical use." Its user guide adds, "Your Apple Watch is not a medical device," and Apple suggests you talk to your healthcare provider before making health decisions.

## What does Vitals show on my Apple Watch model?

Apple doesn't publish a model list for Vitals itself, only notes on which models get each metric. The table applies those notes to each group of models. watchOS 27 runs on Series 9 or later, SE 3 and Ultra 2 or later; older models stay on watchOS 26. Vitals is on every model in this table. It came with watchOS 11 in 2024, which needs Series 6 or later, so Series 5 and earlier don't have it.

Every model's overnight view includes heart rate and respiratory rate.

| Your Watch | Fifth overnight metric | Daytime view | Blood oxygen | Wrist temperature |
|---|---|---|---|---|
| Series 12, Ultra 4 (watchOS 27) | HRV | Yes: resting heart rate and HRV | Yes (see note) | Yes |
| Series 9, 10 and 11; Ultra 2 and 3 (watchOS 27) | Sleep duration | No | Yes (see note) | Yes |
| SE 3 (watchOS 27) | Sleep duration | No | No | Apple's pages differ: see below |
| Series 8; Ultra (first generation) (watchOS 26) | Sleep duration | No | Yes (see note) | Yes |
| Series 6 and 7 (watchOS 26) | Sleep duration | No | Yes (see note) | No |
| SE (2nd generation) (watchOS 26) | Sleep duration | No | No | No |

*Note on blood oxygen: on some US models bought on or after 18 January 2024, with part numbers ending in LW/A or LS/A, blood oxygen is analysed on iPhone and shows in the Health app, not in Vitals. Apple says Blood Oxygen isn't supported on Apple Watch SE. Source: Apple Support.*

Wrist temperature is one of the overnight metrics; Apple's Vitals page says it needs Series 8 or later or any Ultra. **Apple Watch SE 3 is the open question.** That page doesn't list it, but Apple's SE 3 tech specs say temperature sensing is available on SE 3, and Apple's SE 3 announcement says wrist temperature sensing "adds to the other key health metrics available in the Vitals app." If you have SE 3, check your model's tech specs.

If you're looking for HRV on a model without it in Vitals, your readings still go to the Health app. Our guide to [seeing HRV on Apple Watch](/blog/how-to-see-hrv-apple-watch/) shows where, model by model.

## What does "outlier" mean in Vitals?

An outlier is a reading outside your own typical range. Vitals builds each range from your nights, not from a chart of averages. So the same overnight heart rate can sit in the middle of one person's range and be an outlier for someone else. An outlier tells you last night was unusual for you, not that the number is high or low in general.

One outlier on its own is information. When two or more land on the same night, that's when your Watch speaks up.

Apple names a few things that can move your metrics: "your medications, elevation, alcohol intake, or even illness." That's Apple's list. Vitals doesn't tell you which one, if any, was behind a given night.

**A made-up example.** Saturday: a late night out with a couple of drinks. Sunday morning: overnight heart rate and sleep duration are both outside your range, and a notification arrives. Monday: everything is back in your typical range. Our post on [what a drink does to your Apple Watch numbers](/blog/alcohol-hrv-resting-heart-rate/) looks at what studies found overnight.

## When does Vitals send a notification?

Vitals notifications are on by default. Apple says you get one when at least two of your overnight metrics are outside your typical range, and it arrives the next morning with possible factors, such as medications, elevation changes or illness.

**To turn notifications on or off:** open Settings on your Watch, tap Vitals, then use the Notifications switch.

**To see the last 7 days on your Watch:** open Vitals and tap the Calendar button in the top-left corner. Turn the Digital Crown for detail, and tap More Info for context. On Series 12 or Ultra 4, tap the Overnight Vitals button to switch to daytime vitals, and the Daytime Vitals button to switch back.

**To see more on iPhone:** open the Health app, tap Browse, then Vitals, or search for Vitals. The chart starts on a daily view, with weekly, monthly and 6-month views too. Apple says the Metrics view shows each metric and the number of outliers, and the States view shows how many days were within a High, Typical or Low range. The Health app was redesigned in iOS 27.3, and Apple's Readiness guide still lists Vitals among the Browse categories; if your screen doesn't match, search.

## Why is my Vitals app not showing anything?

Work through these in order. Each one comes from Apple's support pages.

1. **It hasn't had 7 nights yet.** Apple says to wear your Watch to sleep for 7 days to set your typical range. Until then there's no range to compare with.
2. **Sleep tracking isn't set up.** Vitals needs Sleep set up with Track Sleep with Apple Watch and Sleep Focus turned on. Check in the Health app on iPhone: Browse › Sleep, or search for Sleep.
3. **Your Watch ran out of charge or came off.** Apple suggests charging to at least 30% before bed and wearing your Watch to sleep for at least an hour for sleep tracking.
4. **Low Power Mode was on overnight.** Apple says it turns off background heart rate and blood oxygen measurements, including during sleep.
5. **The fit.** Apple asks for a comfortable fit, since a loose Watch may give inaccurate readings. The sensors work only on top of your wrist, close to your skin, and some tattoos can block the sensor's light.
6. **Out-of-date software.** Vitals needs the latest iOS on iPhone and the latest watchOS your Watch can run.
7. **The metric isn't on your model.** Blood oxygen, wrist temperature, HRV and the daytime view depend on your model (see the table above).

## Can I get Readiness on an older Apple Watch?

Not as far as Apple has said. Apple lists the Readiness app only for Apple Watch Series 12 and Apple Watch Ultra 4, for ages 13 and older. watchOS 27 also runs on Series 9 or later, SE 3 and Ultra 2 or later, but Apple doesn't list Readiness for those models, so updating doesn't add it. Apple hasn't announced it for other models.

What you do have on other models:

- **Vitals**, as above: last night against your typical range.
- **Sleep score**, in the Sleep app after you wake.
- **Training Load**: in the Activity app, tap the Workload button. Apple says it compares the intensity and duration of your workouts over the last 7 days with the previous 28.

Our [Readiness score explainer](/blog/apple-watch-readiness-score/) covers what goes into Apple's score, and our post on [Body Battery and Apple Watch](/blog/body-battery-apple-watch/) shows how to ask "how much have I got today?" with Apple's own apps.

## How to use Vitals as a morning recovery check

This takes about two minutes on any model with Vitals. It isn't a score, and doesn't try to be one.

1. **Open Vitals.** Is everything in your typical range?
2. **Glance at your sleep score** in the Sleep app. Our [sleep score guide](/blog/apple-watch-sleep-score/) explains what moves it.
3. **If something's flagged, ask what changed.** A late night, drinks, travel to altitude, a hard session, feeling run down. Usually you'll know.
4. **Take the day as it comes.** Check the numbers against how you feel; your body gets a vote.

| What you see | What it suggests | What to do |
|---|---|---|
| Everything typical | Last night looked like your usual nights | Nothing to act on |
| One outlier | One metric was unusual for you | Note it, and see if it repeats |
| A notification (two or more outliers) | Last night was unusual for you on several counts | Think about Apple's listed factors; go gently if you feel off |
| Outliers several mornings in a row with no clear reason, or you feel unwell | Something has stayed unusual for you | Talk to a doctor |

Vitals can't tell you what's going on in your body. Apple says its measurements aren't intended for medical use and suggests consulting your healthcare provider before making health decisions. If you feel unwell, or a number worries you, talk to a doctor.

## Seeing more than one night

Vitals is built around last night. PulseCanvas, our app, looks at the longer run. Its Signals view shows 24 numbers, from HRV and resting heart rate to sleep, breathing rate, wrist temperature and blood oxygen, each against your usual. It learns your usual over your first 14 nights and can read up to 60 days of history when you connect, and the Morning report shows how you slept and how full your cup is when you wake. HRV, resting heart rate and sleep are free; all 24 numbers are part of Unlimited. It works on any Apple Watch with watchOS 26 or later, needs no account, and keeps your health data on your device. Its scores are PulseCanvas estimates, it isn't a medical device, and it isn't affiliated with or endorsed by Apple.

{{app_line}}
