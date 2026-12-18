---
title: What is a good HRV on Apple Watch? Why yours is personal
description: No single HRV number is good for everyone. What Apple Watch measures, typical values by age from a study of 1,906 adults, and how to find your usual.
seo_title: Good HRV on Apple Watch: what's normal for you
date: 2026-12-21
status: scheduled
reviewed: 2026-12-18
pillar: hrv
hero: /img/shots/04-signals.jpg
hero_alt: PulseCanvas Signals on iPhone with sample data: HRV beat to beat (RMSSD) at 48 ms against a usual of 50 to 64, and HRV overall (SDNN) at 61 ms against a usual of 60 to 76
tags: good hrv apple watch, what is a good hrv, hrv by age, normal hrv apple watch, heart rate variability, sdnn
sources: Apple Developer documentation: heartRateVariabilitySDNN | https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilitysdnn
  Apple: Using Apple Watch to measure heart rate, calorimetry, and activity (2024) | https://www.apple.com/health/pdf/Heart_Rate_Calorimetry_Activity_on_Apple_Watch_November_2024.pdf
  Apple Newsroom: Apple advances health and fitness capabilities using Apple Intelligence (September 2026) | https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/
  Apple Support: Monitor your heart rate with Apple Watch | https://support.apple.com/en-us/120277
  Apple Support: Track your overnight and daytime vitals with Apple Watch | https://support.apple.com/en-us/120142
  Apple Support: Heart Rate on Apple Watch | https://support.apple.com/guide/watch/heart-rate-apda88aefe4c/watchos
  Apple Support: View your data in Health on iPhone | https://support.apple.com/guide/iphone/view-your-health-data-iphe3d379c32/ios
  Shaffer and Ginsberg (2017), An overview of heart rate variability metrics and norms, Frontiers in Public Health | https://pmc.ncbi.nlm.nih.gov/articles/PMC5624990/
  Voss et al. (2015), Short-term heart rate variability: influence of gender and age in healthy subjects, PLoS One | https://pmc.ncbi.nlm.nih.gov/articles/PMC4378923/
  Brozat, Böckelmann and Sammito (2025), Systematic review on HRV reference values, Journal of Cardiovascular Development and Disease | https://pmc.ncbi.nlm.nih.gov/articles/PMC12194801/
  Hernando et al. (2018), Apple Watch heart rate variability measurements during relax and mental stress in healthy subjects, Sensors | https://pmc.ncbi.nlm.nih.gov/articles/PMC6111985/
  Cleveland Clinic: Heart rate variability (HRV) | https://my.clevelandclinic.org/health/symptoms/21773-heart-rate-variability-hrv
---

::: answer
**In short:** there's no single good HRV number. In the Health app, Apple Watch reports heart rate variability as SDNN, in milliseconds, and in healthy adults it varies widely from person to person and tends to fall with age, so a reading that's typical for one person can be low or high for another. A good HRV for you is one that sits in your own usual range, and a few weeks of readings in the Health app will show you where that is.
:::

## Is there a "good" HRV number?

Not one that fits everyone. A 2025 systematic review of the research on HRV reference values concluded that there are no generally accepted normal values yet. The studies measured HRV in such different ways that their results couldn't be combined, though a few large ones give a rough idea of what's typical.

Cleveland Clinic puts it simply: an HRV that's normal for one person may not be normal for someone else. Higher isn't automatically better either. A review of HRV measures points out that some heart rhythm problems can push HRV up.

So if you're wondering whether 40 ms is a good HRV, the honest answer is that it depends on whether 40 is usual for you.

## What does Apple Watch measure?

Apple Watch records HRV as **SDNN**: the standard deviation of the time between normal heartbeats, in milliseconds. In plain terms, it's how much the gaps between your beats spread out during a reading.

Apple explains how the readings happen:

- **Only when you're still.** Apple Watch records the time between beats in the background, but only when you're still enough to get a measurement.
- **Every few hours by default.** Apple's 2024 paper says it tries about every four hours by default, or more often if you've turned on irregular rhythm notifications or AFib History. On Apple Watch Series 12 and Apple Watch Ultra 4, Apple says HRV is measured as often as every five minutes.
- **During Breathe.** Every Breathe session in the Mindfulness app records a reading too.
- **Recovery HRV on newer models.** On Series 12 and Ultra 4, watchOS 27 adds Recovery HRV to the Heart Rate app, which Apple ties to short-term stress and recovery, and Vitals checks it against your personal baseline. Apple's support pages don't say how it's calculated, so don't compare it number for number with the HRV readings in the Health app.

**How accurate is it?** A small 2018 study of 20 young, healthy volunteers found that the beat-to-beat timings from Apple Watch agreed closely with a chest strap, both at rest and during a mild mental stress test, although the Watch missed about one interval in ten. The study used an older Apple Watch running watchOS 4.2, with readings taken through the Breathe app while the volunteers sat still, so it didn't test current models or background readings. That's encouraging, but it's one small study. Cleveland Clinic notes that an ECG is more accurate than a smartwatch, and a Watch reading isn't a clinical test.

## What is a normal HRV by age?

The clearest picture of how wide "normal" is comes from a 2015 study that reported both SDNN and RMSSD for 1,906 healthy adults aged 25 to 74, from a population study in the Augsburg region of Germany. Each person rested lying down for 5 to 10 minutes, then had a 5-minute ECG. People with known conditions such as diabetes, and people taking medicines that affect heart rate, were left out.

| Age | SDNN, women | SDNN, men | RMSSD, women | RMSSD, men |
|---|---|---|---|---|
| 25–34 | 49 ± 19 | 50 ± 21 | 43 ± 23 | 40 ± 20 |
| 35–44 | 45 ± 21 | 45 ± 17 | 35 ± 19 | 32 ± 17 |
| 45–54 | 37 ± 14 | 37 ± 15 | 26 ± 14 | 23 ± 11 |
| 55–64 | 31 ± 12 | 33 ± 15 | 21 ± 12 | 20 ± 11 |
| 65–74 | 28 ± 12 | 30 ± 13 | 19 ± 12 | 19 ± 11 |

*Average ± standard deviation, in milliseconds, rounded to whole numbers (Voss et al., 2015). The standard deviation shows how spread out people were. SDNN is the measure Apple Watch reports in the Health app.*

Three things stand out:

- **HRV falls with age.** Average SDNN drops from about 50 ms in the youngest group to under 30 ms in the oldest.
- **The spread is wide.** The ± figures for SDNN run from 12 to 21 ms, and the biggest are as large as the whole fall from the youngest group to the oldest. Healthy people of the same age can sit far apart.
- **On these two measures, women and men were alike.** In every age group, the differences between women and men weren't statistically significant.

Other research points the same way. A review of 44 short-term studies with more than 21,000 healthy adults put average SDNN at 50 ms across the 27 studies that reported it, but the averages of those studies ranged from 32 to 93 ms.

Read the table as a picture of how much people differ, not as a score to beat. It's one study of one population, measured lying down with an ECG, which isn't how Apple Watch measures.

## Why your Apple Watch number may not match a chart

Four things make HRV charts hard to compare with your own readings:

1. **Recording length.** Longer recordings give higher SDNN, and researchers warn that 24-hour, short-term and ultra-short-term values aren't interchangeable. You may see cut-offs of 50 and 100 ms quoted for SDNN, but those were set for 24-hour heart recordings. In a study of 2,079 adults aged 25 to 41 who wore a 24-hour monitor, average SDNN was 147 ms for women and 160 ms for men, about three times the 5-minute values above. Each Apple Watch reading comes from a stretch of beats recorded while you're still, not from a whole day.
2. **A different measure.** RMSSD looks at how much each gap between beats differs from the next one, and the 2025 review found it in more studies than SDNN (46 against 41). In the table above, RMSSD came out lower than SDNN in every age group, in the same people. Apple Health keeps the beat-to-beat timings behind each reading, which apps can use to work out other measures, such as RMSSD. If a chart doesn't say which measure it uses, you can't compare it with your Health app numbers.
3. **Time of day.** Short readings depend strongly on when they're taken, so a mid-afternoon reading and one from first thing in the morning aren't a fair comparison.
4. **Breathing.** Slower, deeper breaths make your heart rate rise and fall more with each breath, and that swing is a big part of what a short reading picks up. Readings from a Breathe session can run higher than background ones. (It's also why [slow breathing patterns](/blog/box-breathing-4-7-8-cyclic-sighing/) are linked with higher HRV.)

## How to find your usual HRV on Apple Watch

1. On iPhone, open the Health app and tap Browse › Heart › Heart Rate Variability.
2. Switch to the week or month view. One reading tells you little; a month of them shows where you usually sit.
3. Find the band where most of your readings fall, and set aside the odd very high or very low one. That band is your usual range.
4. Compare like with like. For one steady reading a day, do a one-minute Breathe session in the Mindfulness app at the same time each morning, sitting the same way, and compare those readings only with each other.
5. On Series 12 or Ultra 4, let the Vitals app do some of this for you. Wear your Watch to sleep for 7 nights and it sets a typical range for each overnight measurement, including HRV. If you want to know how that feeds Apple's daily score, see [the Readiness score explained](/blog/apple-watch-readiness-score/).

### A worked example

Say your month view shows readings between 24 and 58 ms, and most of them land between 32 and 45. That's your usual range. A reading of 30 the morning after a late night is a little below it, and on its own it isn't worth much thought.

If most of your readings sat below 30 for a couple of weeks, that would be a change worth noticing. Ask what else has changed: sleep, training, a demanding stretch at work, a drink or two more than usual, or a cold coming on. The number can tell you something has shifted. It can't tell you why.

## What moves HRV from day to day?

- **Sleep and stress.** Cleveland Clinic lists poorer sleep and stress among the things linked with lower HRV. Our guide to [stress on Apple Watch](/blog/stress-on-apple-watch/) covers what your Watch can and can't show about it.
- **Alcohol, illness, medications and elevation.** Apple names these as things that can move your overnight measurements.
- **Posture, movement and breathing.** Sitting rather than lying down, having just moved, or breathing slowly can change a reading a little or a lot.
- **Age and fitness, over years.** HRV tends to fall with age and to rise with aerobic fitness.

None of these makes a single number good or bad. They're the first things to look at when your readings drift away from your usual. If a busy stretch seems to be behind a dip, a minute of [slow breathing](/tools/breathing-timer/) is an easy thing to try.

Apple says its Vitals readings aren't intended for medical use, and Cleveland Clinic suggests a healthcare provider is the best person to help you understand your HRV. If your readings stay well below your usual and you don't know why, you feel unwell, or a number worries you, talk to a doctor.

## Seeing your HRV against your usual

Scrolling the Health app works, but it's slow. PulseCanvas does the comparison for you. It reads up to 60 days of your history when you connect it and learns your usual over your first 14 nights. Its Signals screen then shows HRV, resting heart rate and other numbers, each against your own usual range rather than a chart of other people, and the Hours view shows HRV in any hour when your Watch took a reading. All 24 numbers and every hour in detail are part of Unlimited.

{{app_line}}
