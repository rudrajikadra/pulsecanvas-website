---
title: How to see HRV on Apple Watch (and get more readings)
description: Where HRV shows up on Apple Watch and iPhone for your model, how often your Watch takes a reading, and how to get more readings when you want them.
seo_title: How to see HRV on Apple Watch, on every model
date: 2026-12-28
status: scheduled
reviewed: 2026-12-19
pillar: apple-watch
hero: /img/shots/02-hours.jpg
hero_alt: PulseCanvas Hours on iPhone with sample data: the 2 pm to 3 pm card shows heart rate 84 bpm and an HRV reading of 26 ms, beside Apple Watch showing the afternoon's hour-dots
tags: how to see hrv on apple watch, apple watch hrv not showing, how often does apple watch measure hrv, recovery hrv, heart rate variability, health app
sources: Apple Support: Monitor your heart rate with Apple Watch | https://support.apple.com/en-us/120277
  Apple Support: Track your overnight and daytime vitals with Apple Watch | https://support.apple.com/en-us/120142
  Apple Support: Heart Rate on Apple Watch | https://support.apple.com/guide/watch/heart-rate-apda88aefe4c/watchos
  Apple: Using Apple Watch to measure heart rate, calorimetry, and activity (2024) | https://www.apple.com/health/pdf/Heart_Rate_Calorimetry_Activity_on_Apple_Watch_November_2024.pdf
  Apple Newsroom: Apple advances health and fitness capabilities using Apple Intelligence (September 2026) | https://www.apple.com/newsroom/2026/09/apple-advances-health-and-fitness-capabilities-using-apple-intelligence/
  Apple Developer documentation: heartRateVariabilitySDNN | https://developer.apple.com/documentation/healthkit/hkquantitytypeidentifier/heartratevariabilitysdnn
  Apple Support: Breathe in the Mindfulness app on Apple Watch | https://support.apple.com/guide/watch/apd371dfe3d7/watchos
  Apple Support: View your data in Health on iPhone | https://support.apple.com/guide/iphone/view-your-health-data-iphe3d379c32/ios
  Apple Support: Use Low Power Mode on your Apple Watch | https://support.apple.com/108320
  Apple Support: Get the most accurate measurements using your Apple Watch | https://support.apple.com/105002
  Apple Newsroom: watchOS 26 delivers more personalized ways to stay active and connected (June 2025) | https://www.apple.com/newsroom/2025/06/watchos-26-delivers-more-personalized-ways-to-stay-active-and-connected/
  Shaffer and Ginsberg (2017), An overview of heart rate variability metrics and norms, Frontiers in Public Health | https://pmc.ncbi.nlm.nih.gov/articles/PMC5624990/
---

::: answer
**In short:** on every Apple Watch, your heart rate variability (HRV) readings go to the Health app on iPhone: Browse › Heart › Heart Rate Variability, or search for Heart Rate Variability. Only Apple Watch Series 12 and Apple Watch Ultra 4 also show HRV on the Watch itself, in the Heart Rate app and in Vitals. To get an extra reading any time, sit still and do a one-minute Breathe session in the Mindfulness app.
:::

## Can you see HRV on Apple Watch?

Yes, but where you see it depends on your model. Every Apple Watch takes HRV readings in the background and saves them to the Health app on iPhone. Apple Watch Series 12 and Apple Watch Ultra 4 also show HRV on the Watch: in the Heart Rate app, under Heart Rate Variability (Apple calls this recovery HRV), and in the Vitals app. On other models, your Watch takes the readings but has no screen for them, which is why so many people look for HRV on their Watch and find nothing.

In the Health app, HRV is recorded as SDNN: the standard deviation of the time between normal heartbeats, in milliseconds. What your number means is covered in [what a good HRV on Apple Watch is](/blog/good-hrv-apple-watch/); this page is about finding the readings and getting more of them.

## Where to find HRV, model by model

watchOS 27 runs on Apple Watch Series 9 or later, Apple Watch SE 3 and Apple Watch Ultra 2 or later. Older models that aren't on that list, such as Series 6 to 8, SE (2nd generation) and the first Ultra, stay on watchOS 26.

| Your Watch | On the Watch | In the Health app | In Vitals | How often HRV is measured |
|---|---|---|---|---|
| Series 12, Ultra 4 (watchOS 27) | Heart Rate app › Heart Rate Variability | Browse › Heart › Heart Rate Variability | Overnight (in place of sleep duration) and in the daytime view | As often as every five minutes, while you're still |
| Series 9, 10 and 11, SE 3, Ultra 2 and 3 (watchOS 27) | No HRV screen | Browse › Heart › Heart Rate Variability | No HRV in Vitals | About every four hours by default, while you're still |
| Series 6 to 8, SE (2nd generation), Ultra (first generation) (watchOS 26) | No HRV screen | Browse › Heart › Heart Rate Variability | No HRV in Vitals | About every four hours by default, while you're still |

*On every model, each Breathe session of a minute or more also records a reading. Sources: Apple Support, Apple Newsroom (September 2026) and Apple's 2024 paper on heart rate measurement.*

For HRV in Vitals on Series 12 or Ultra 4, set up Sleep with Track Sleep with Apple Watch and Sleep Focus turned on. Wear your Watch to sleep for 7 nights and Vitals sets your typical range. Apple says Vitals measurements aren't intended for medical use.

## How to see HRV in the Health app on iPhone

1. Open the Health app on iPhone.
2. Tap Browse, then Heart, then Heart Rate Variability. Or tap the search field and type Heart Rate Variability.
3. Use the tabs at the top to switch between weekly, monthly and yearly views.
4. Scroll down and tap Show All Data. This lists every reading on its own, so you can see when each one was taken.
5. To keep HRV on your first screen, tap Add to Pinned. You may need to scroll down to find it.

Health app layouts vary: Apple's own guide allows for Summary being missing, and notes that not all features are available on all iPhone models. If your screen doesn't match these steps, use the search field.

## How to see HRV on Apple Watch Series 12 and Ultra 4

**In the Heart Rate app:**

1. Open the Heart Rate app on your Watch.
2. Turn the Digital Crown to Heart Rate Variability.
3. Tap the Info button for Apple's explanation.

**In the Vitals app:**

1. Open Vitals. It starts on the overnight view, where HRV takes the place of sleep duration.
2. Tap the Sleep button in the top-right corner to switch to the daytime view, which shows resting heart rate and HRV.

Apple says Recovery HRV "can be an indicator of stress and recovery". Our guide to [stress on Apple Watch](/blog/stress-on-apple-watch/) covers what that does and doesn't mean. Apple also says Series 12 and Ultra 4 give two separate variants of HRV, Recovery HRV and overall HRV, and that overnight Vitals checks Recovery HRV against your personal baseline. Its pages don't say how Recovery HRV is calculated, so don't compare it number for number with the SDNN readings in the Health app.

## How often does Apple Watch measure HRV?

Apple's numbers come from its 2024 paper on heart rate measurement and its September 2026 watchOS 27 announcement.

| When | How often your Watch tries to take a reading |
|---|---|
| By default | Every four hours |
| With irregular rhythm notifications on | Every two hours |
| With AFib History on | Every 15 minutes |
| On Series 12 and Ultra 4 | As often as every five minutes |
| During a Breathe session of a minute or more | One reading per session |

These are attempts, not promises. Apple says readings are taken only when you're still enough to get a measurement, so "the number of measurements you see will vary according to your activity level". On a busy, active day, gaps of more than four hours are normal.

Irregular rhythm notifications and AFib History change how often your Watch looks, but they're heart rhythm features with their own purpose, not HRV settings. Apple says irregular rhythm notifications are meant for adults who haven't been told they have AFib, and AFib History for adults who already have it. Neither is a way to collect more HRV readings. Apple also notes that in AFib, irregular beats the Watch can't filter out may affect the SDNN reading, so if you have AFib, ask your doctor about your readings.

## How to take an HRV reading whenever you want

You don't need to wait for your Watch. Apple's paper says a Breathe session, which asks you to stay still for a minute or more, saves an HRV reading to the Health app along with your heart rate.

1. Sit down somewhere quiet and rest your arm.
2. Open the Mindfulness app on your Watch.
3. Optional: tap the More Options button next to Breathe, tap Duration, and choose a length between 1 and 5 minutes.
4. Tap Breathe. Breathe in slowly as the animation grows and out as it shrinks. Keep your wrist still.
5. When the session ends, your heart rate appears on the Summary screen.

To find that reading afterwards, open the Health app on iPhone, go to Heart Rate Variability and tap Show All Data. Look for the reading from the time of your session.

**Compare like with like.** Slow, deep breathing makes your heart rate rise and fall more with each breath, and a review of HRV measures notes that values taken during paced breathing and normal breathing can differ significantly. So a Breathe reading can run higher than a background one. Position, movement and recent activity can also change a short reading a little or a lot. For one reading a day you can track, do a Breathe session at the same time, sitting the same way, and compare those readings only with each other.

If you want to change the pace, open Settings on your Watch, tap Mindfulness, then Breath Rate to set the number of breaths per minute. Our guide to [breathing at six breaths a minute](/blog/resonance-breathing-six-breaths-a-minute/) looks at the slow pace used in HRV research, and the free [breathing timer](/tools/breathing-timer/) paces you on any screen. If slow breathing makes you dizzy or short of breath, stop and breathe normally.

## Why is my Apple Watch not recording HRV?

Work through these in order:

- **You were moving.** Readings need you to be still, so an active day leaves gaps. That's normal.
- **Low Power Mode is on.** Apple says it turns off background heart rate measurements, including during sleep.
- **Heart Rate is off in Privacy.** Apple says that with this switch off, you won't get a heart rate measurement. On your Watch, open Settings › Privacy & Security › Health › Heart Rate. On iPhone, open the Watch app, tap My Watch, then Privacy, and turn on Heart Rate.
- **Wrist Detection is off.** Apple says background heart rate readings aren't taken while Wrist Detection is off. To check, open the Watch app on iPhone and tap My Watch, then Passcode.
- **The fit or skin contact.** The sensors work only on top of your wrist, close to your skin. Apple suggests a fit that's not too tight and not too loose, and a clean, dry wrist, since water and sweat can cause a poor recording. Some tattoos can block the sensor's light, and in cold weather there may be too little blood flow in your wrist for a reading.
- **Continuous Measurements, on Series 12 and Ultra 4.** This switch, in the Watch app on iPhone › Apps › Heart, turns the real-time heart rate chart on and off. Apple doesn't say it affects HRV readings.
- **Out-of-date software.** Check that iPhone and your Watch are up to date; Apple lists this as a requirement for Vitals.

If readings stay missing for days and none of these explain it, Apple Support can help. If a number you do see worries you, or you feel unwell, talk to a doctor.

## Seeing HRV hour by hour

The Health app lists your readings, but it doesn't line them up with your day. PulseCanvas does. Its Hours view shows each hour's heart rate, steps and Reserve, plus HRV in any hour when your Watch took a reading, and Signals shows HRV against your usual. It works on any Apple Watch with watchOS 26 or later, so you don't need Series 12 or Ultra 4. Every hour in detail and the full HRV view are part of Unlimited.

{{app_line}}
