---
layout: ../../../layouts/Guide.astro
title: "Time study: how to do one, standard time calculator and example"
description: "How to run a time study: break the job into steps, take readings, check the sample size with the t-distribution and calculate normal and standard time. Free Excel sheet."
updated: "2026-12-17"
image: "/img/video-zaman-etudu/og.jpg"
topic: "Standard time & sample size"
group: "time-study"
alt: "/tr/rehber/zaman-etudu-nasil-yapilir/"
tool:
  name: "Video Work Study"
  cta: "Do the calculations in this guide from video, with nothing to install. The video never leaves your device."
  url: "https://zaman-etudu.ysfdurak.com/?lang=en"
  project: "/en/projects/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/olcum-en.webp"
---

**Short answer:** Break the job into steps with a clear start and end point. Observe each step enough times and find the mean. Multiply it by a performance rating to get **normal time**, then add an allowance to get **standard time**. Decide how many readings are enough with the t-distribution, not by guessing.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/zaman-etudu/kronometre.webp" width="1200" height="900" alt="A mechanical stopwatch on a black background" loading="lazy" decoding="async" />
  <figcaption>A moment missed with a stopwatch is gone; on video you can find the end of a step frame by frame.</figcaption>
</figure>

## Standard time calculator

<div class="ka" data-hesap="sure"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> an observation sheet for 20 readings per step. The Excel version works out the readings needed and the standard time for each step separately, and includes the 260 readings of the sewing line in this guide as an example. <a class="btn kucuk" href="/dosya/time-study-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/time-study-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

The steps below use a packing job as the example.

## What is a time study for?

It measures how long a trained person needs to do a job at a normal pace with the agreed method. The resulting **standard time** is the basis for:

- Capacity: how many cartons can one person pack in an hour?
- Staffing: how many people does this volume need?
- [Line balancing](/en/guides/yamazumi-line-balancing/): is the work shared evenly between stations?
- Improvement: did the new method really save time?

## 1. Break the job into steps

Before timing anything, split the job into steps with a **clear start and end point**. Example, a carton packing station:

| Step | Starts when | Ends when |
| --- | --- | --- |
| Erect carton | The hand picks up the flat carton | The carton is put on the table |
| Place items | The hand reaches for the first item | The last item is in the carton |
| Tape | The hand picks up the tape | The tape is cut |
| Label | The hand reaches for the label | The carton is pushed to the conveyor |

If the limits are vague, two people will time the same step differently and the results cannot be compared. Mark waiting, breakdowns and other jobs separately and leave them out of the standard time, but keep the record: it shows where time is lost.

## 2. Take readings and find the mean

Time each step over many cycles. Ten readings of the taping step, in seconds:

`12.4 · 11.8 · 13.1 · 12.0 · 12.7 · 11.5 · 12.9 · 13.4 · 12.2 · 11.9`

- Mean: **12.39 s**
- Standard deviation: **0.62 s**

### Which readings belong in the mean?

Nothing distorts a mean more than mixing different kinds of time in one list. For every long reading, first decide what it is:

| Situation | Example | What to do |
| --- | --- | --- |
| Part of the job, every cycle | Cutting the tape | Include it in the mean |
| Part of the job, but occasional | Pallet change every 20 cartons | Time it separately, add its share |
| Small unavoidable delay | The tape jammed and was freed | Covered by the allowance |
| Personal needs, fatigue | Drinking water | Covered by the allowance |
| Unrelated to the job | Phone, chat | Leave out, make a note |
| Breakdown, waiting for material | Out of cartons, 4 minutes lost | Leave out, follow up as a problem |

**When is a delay an allowance and when is it a problem?** If it is short and part of the nature of the work, it belongs in the allowance: the operator fixes it and carries on. If someone has to be called or the work stops, it is a separate problem; write down its length and cause.

**How do you add occasional work?** A pallet change that takes 60 seconds every 20 cartons adds 60 ÷ 20 = **3 seconds** per carton. Forget it and every target is 3 seconds short. Put it into the mean as it is and the time is inflated.

## 3. Are there enough readings?

Fixed rules such as "10 readings will do" ignore how much the job varies. The right question is: **how far could the true mean be from the mean I found?**

> Relative error (%) = t × s ÷ (√n × mean) × 100

Here `t` is the Student t value for the chosen confidence level and `n − 1` degrees of freedom, `s` is the standard deviation and `n` the number of readings. With 95% confidence and 9 degrees of freedom, t ≈ 2.262:

> 2.262 × 0.62 ÷ (√10 × 12.39) × 100 ≈ **3.6%**

For a target of ±5%, 10 readings are **enough**. For ±2% you would need about **27**.

A variable job looks very different. Suppose the same step had only four readings: 12.4, 15.8, 10.1 and 13.0 seconds. The relative error rises to **29%**, and ±5% would take about **54 readings**. Find out why the times vary so much (method, material, interruptions) before you measure more.

### Case study: are 20 readings enough?

In a textile workshop the 13 steps of one sewing line were timed **separately**, with 20 readings each. Even when one person does two jobs, their times are not merged into one reading; otherwise you cannot see which job got longer. The target was ±5% at 95% confidence. Three of the steps (mean ± standard deviation):

| Step | Error | Readings needed |
| --- | --- | --- |
| Neck binding<br>68.0 ± 4.3 s | 2.9% | **9** |
| Shoulder tack<br>30.8 ± 3.9 s | 5.9% | **27** |
| Join casing ends<br>78.5 ± 12.0 s | 7.2% | **39** |

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/case-spread.svg" width="560" height="384" alt="Spread of 20 readings around the mean for three steps: neck binding is tight, shoulder tack and joining the casing ends are wide" loading="lazy" decoding="async" />
  <figcaption>Each dot is one reading. The further the dots spread from the mean, the more readings you need.</figcaption>
</figure>

Same line, same number of readings: too many for one step and too few for two. Twenty were enough for 10 of the 13 steps and not for 3. So the habit of "always 20" misleads. Take 10 to 20 readings, work out the number needed **for each step separately**, and carry on only with the steps that fall short.

<figure class="rehber-gorsel">
  <a href="/img/rehber/formlar/time-study-worksheet.webp" title="Open full size"><img src="/img/rehber/formlar/time-study-worksheet.webp" width="1060" height="600" alt="Completed time study sheet: 20 readings, mean, rating and standard time for each of the 13 steps" loading="lazy" decoding="async" /></a>
  <figcaption>The sheet completed for the sewing line: one row per step, one column per reading.</figcaption>
</figure>

Take extra readings with the same operator and the same method. If the new readings are clearly tighter or wider than the first set, find out what changed before you pool them.

## 4. Rating: from mean to normal time

The person you observe does not always work at a normal pace. The observer rates the pace against normal: 100% is normal, 110% is 10% faster.

> Normal time = Mean time × Rating ÷ 100

With a rating of 105%:

> 12.39 × 1.05 ≈ **13.01 s**

Rating is a judgement. Having two observers rate the same work independently and talk through the differences reduces the error noticeably.

## 5. Allowance: from normal to standard time

Nobody works eight hours without a pause. The allowance covers personal needs, fatigue and small unavoidable delays. In the example it is **12%** (personal 5%, fatigue 4%, unavoidable delay 3%).

> Standard time = Normal time ÷ (1 − Allowance)

> 13.01 ÷ (1 − 0.12) ≈ **14.78 s**

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/time-steps.svg" width="560" height="278" alt="Mean time 12.39 seconds, normal time 13.01, standard time 14.78 seconds" loading="lazy" decoding="async" />
  <figcaption>Using the mean as the target ignores both the rating and the allowance.</figcaption>
</figure>

**The mean is not the standard time.** With the mean as the target, the expected output is 3,600 ÷ 12.39 ≈ 291 cartons an hour. With the standard time it is 243. The 48 cartons in between were never achievable, and people get called slow for missing them.

Some sources add the allowance as `Normal × (1 + Allowance)`. At the same percentage this gives a slightly shorter time (14.57 s here). Both are in use; the sewing line case uses this second form. What matters is that your company agrees on one and always uses it.

## 6. Use the result

| | Value |
| --- | --- |
| Mean time | 12.39 s |
| Normal time (rating 105%) | 13.01 s |
| Standard time (allowance 12%) | 14.78 s |
| Hourly capacity (3,600 ÷ 14.78) | about 243 cartons |

This is the taping step only. The standard time of the station is the sum of its steps. Compare it with takt time (available time ÷ demand) to see how many people you need.

**Related methods:** For long, varied jobs, [work sampling](/en/guides/work-sampling/) gives an answer with less effort; use the step times to build a [Yamazumi chart](/en/guides/yamazumi-line-balancing/); when one step keeps running long, look for the cause with a [fishbone and 5 Whys](/en/guides/fishbone-5-whys/). For one-off project tasks rather than repeated steps, estimate with three points and run a [Monte Carlo schedule analysis](/en/guides/monte-carlo-project-schedule/).

## Common mistakes

- **Putting waiting into the mean.** Waiting for a forklift is not a step of the job. Record it separately and treat it as its own problem.
- **Deleting outliers silently.** A long reading may point to a real problem. Note the reason, then leave it out.
- **Guessing the number of readings.** In a variable job, a few readings give a misleading mean.
- **Generalising from one person.** Observe different people and shifts where you can.

## Frequently asked questions

**How many readings should I take?** Start with 10, work out the relative error and carry on if it is too large. No fixed number suits every job.

**Should I time the best operator?** No. Choose someone who knows the job, follows the standard method and works close to a normal pace. Correcting a very fast or very slow person with a rating makes the error larger.

**What if people slow down because they are being timed?** Explain the purpose first, leave out the first few cycles and spread the study over different hours.

**When should standard times be renewed?** When the method, tool, layout or product changes. Otherwise check a sample once a year.

## Time study from video

With a stopwatch you have to watch, time and take notes at once. With video you film the job once and watch it as often as you like: pausing does not distort the time, you find the end of a step frame by frame, and you can separate parallel work from waiting.

[Video Work Study](https://zaman-etudu.ysfdurak.com/?lang=en) does all the calculations above in the browser, including sample size, rating, allowance and an Excel export. It is free, needs no account or installation, and the video stays on your computer. To share the measured work between people, continue with [line balancing](/en/guides/yamazumi-line-balancing/); for irregular work, use [work sampling](/en/guides/work-sampling/).

## Sources

- Kanawaty, G. (ed.) (1992). *Introduction to Work Study* (4th ed.). International Labour Office (ILO).
