---
layout: ../../../layouts/Guide.astro
title: "Work sampling: sample size, confidence interval and worked example"
description: "Work sampling step by step: random observations, category shares, confidence intervals and how many observations you need. Two worked examples and a free Excel sheet."
updated: "2026-12-17"
image: "/img/video-zaman-etudu/og.jpg"
topic: "n = z²·p·(1−p) / e²"
group: "time-study"
alt: "/tr/rehber/is-orneklemesi-nedir/"
tool:
  name: "Video Work Study"
  cta: "Do work sampling from video: random moments, category shares and the sample size are worked out for you."
  url: "https://zaman-etudu.ysfdurak.com/?lang=en"
  project: "/en/projects/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/is-orneklemesi-en.webp"
---

**Short answer:** Work sampling shows **what a person's or machine's time is spent on**. You make short observations at **random moments** through the day and put each one into a category. A category's share of the observations estimates its share of the time. The more observations, the tighter the estimate, and you can work out in advance how many you need.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/is-orneklemesi/forklift-depo.webp" width="1200" height="900" alt="A yellow reach truck in a large warehouse" loading="lazy" decoding="async" />
  <figcaption>For roles that change from minute to minute, such as a forklift operator, work sampling shows where the time goes.</figcaption>
</figure>

## How it differs from a time study

| | Time study | Work sampling |
| --- | --- | --- |
| Question | How many seconds does this job take? | What percentage of time goes where? |
| Suits | Repetitive, short-cycle work | Irregular, long or varied work |
| Observation | Every cycle from start to end | A brief look at random moments |
| Result | Standard time | Shares with confidence intervals |

A [time study](/en/guides/time-study/) is not practical for a forklift operator, a maintenance technician or a dispatcher. Work sampling makes the waiting and idle time in these jobs visible.

## 1. Define the categories

The list has to be clear, without overlaps, and cover every moment. For a forklift operator:

- Loading and unloading (value-adding)
- Empty travel and walking
- Waiting (dock, order, approval)
- Other (break, chat, charging)

## 2. Choose random moments

Nobody should be able to predict the observations. If you come on the hour, people notice and may behave differently. Regular intervals can also coincide with the rhythm of the job, such as a truck that arrives every hour, and bias the result.

In Excel, `=TIME(8,0,0)+RAND()*TIME(9,0,0)` gives a random moment between 08:00 and 17:00. Format the cell as time and copy it down for the number of rounds you need. Paste as values, sort, drop the ones that fall in breaks and draw new ones.

Keep the sheet simple. One row per moment, one category per moment:

| Time | What was seen? | Note |
| --- | --- | --- |
| 08:17 | Loading | |
| 08:52 | Waiting | Dock 3 full |
| 09:04 | Empty travel | |
| 09:41 | Waiting | Order approval |

**Do not leave the notes empty.** The share tells you how much; the note tells you why. Record the first thing you see, and do not correct it because the person was "just about to start".

<p class="form-indir"><strong>Free worksheet:</strong> a printable sheet for 75 observations and an Excel version that works out the shares, the confidence intervals and how many observations are still missing. The 70 observations of the case in this guide are filled in as an example. <a class="btn kucuk" href="/dosya/work-sampling-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/work-sampling-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## 3. Work out the shares and confidence intervals

400 random observations over one shift:

| Category | Observations | Share | 95% confidence interval |
| --- | --- | --- | --- |
| Loading and unloading | 172 | 43.0% | 38.1% – 47.9% |
| Empty travel and walking | 108 | 27.0% | 22.6% – 31.4% |
| Waiting | 76 | 19.0% | 15.2% – 22.8% |
| Other | 44 | 11.0% | 7.9% – 14.1% |

The share is a simple ratio: `p = observations ÷ total observations`. The confidence interval is:

> p ± z × √( p × (1 − p) ÷ n )

For 95% confidence z ≈ 1.96. For waiting:

> 0.19 ± 1.96 × √( 0.19 × 0.81 ÷ 400 ) = 0.19 ± 0.038 → **15.2% – 22.8%**

About a fifth of the operator's time goes into waiting, and the true figure is very likely between 15% and 23%.

## 4. How many observations do you need?

Choose the target error first, for example **±5 points**:

> n = z² × p × (1 − p) ÷ e²

For the largest category, loading and unloading (p = 0.43, e = 0.05):

> 1.96² × 0.43 × 0.57 ÷ 0.05² ≈ **377 observations**

So 400 observations meet ±5 points for every category. For ±3 points you would need about **1,047**. Doubling the precision takes roughly four times as many observations.

If you have no idea of the share, use p = 0.5. That is the worst case and gives the largest number (385 for ±5 points).

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/observations-error.svg" width="560" height="242" alt="Observations needed by target error: ±10 points 97, ±5 points 385, ±3 points 1,068, ±2 points 2,401" loading="lazy" decoding="async" />
  <figcaption>Observations needed with p = 0.5 and 95% confidence. For most shop-floor decisions ±5 points is enough.</figcaption>
</figure>

### How many days does that take?

If you look at several people or machines in one round, each look is an observation. For 385 observations:

| Plan | Per day | Duration |
| --- | --- | --- |
| 1 operator, 20 rounds a day | 20 | 20 days |
| 4 operators, 20 rounds a day | 80 | 5 days |
| 8 operators, 10 rounds a day | 80 | 5 days |

Rounds spread over several days are more reliable than many rounds in a short time, because days differ. If people observed together wait for the same reason, such as a late truck, the observations are not independent and the real error is larger than the formula says.

## 5. Use the result

In the example **46% of the time** goes into empty travel (27%) and waiting (19%). With "Other" (11%) added, 57% is not value-adding. The next questions:

- At what hours is waiting worst? Is it the dock plan or the flow of orders?
- Does empty travel come from the layout or from how tasks are assigned?
- Are the shares the same across shifts and days?

After an improvement, sample again with the same categories and measure the difference.

## Case study: why does the machine stop?

In a textile workshop, work piles up at the shoulder tacking station. Its machine was observed 70 times in one day:

| State | Observations | Share |
| --- | --- | --- |
| Running | 48 | 68.6% |
| Set-up | 8 | 11.4% |
| No operator | 7 | 10.0% |
| No material | 4 | 5.7% |
| Repair | 3 | 4.3% |

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/case-70-observations.svg" width="560" height="506" alt="70 observations in time order: 48 running, 8 set-up, 7 no operator, 4 no material, 3 repair" loading="lazy" decoding="async" />
  <figcaption>Each square is one observation, in time order from left to right. The table gives the shares; the order shows when stops cluster: set-up always comes in runs.</figcaption>
</figure>

<figure class="rehber-gorsel">
  <a href="/img/rehber/formlar/work-sampling-worksheet.webp" title="Open full size"><img src="/img/rehber/formlar/work-sampling-worksheet.webp" width="1060" height="673" alt="Completed work sampling sheet: time and state of 70 observations, with the category shares below" loading="lazy" decoding="async" /></a>
  <figcaption>The 70 observations on the sheet. The note column stayed empty in this study: we know the shares, but not the reasons.</figcaption>
</figure>

The machine stands still **31.4%** of the time. More than two thirds of the stops are set-up and a missing operator; repair is the smallest share. Anyone who had simply said "that machine keeps breaking down" would have looked in the wrong place.

**How certain is that?** With 70 observations the 95% confidence interval of the stopped share is **20.6% – 42.3%**. The stops are real, but it is too early to say "it stands still a third of the time". For ±5 points:

> 1.96² × 0.314 × 0.686 ÷ 0.05² ≈ **332 observations**

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/case-interval.svg" width="560" height="236" alt="95 percent confidence interval of the stopped share: 20.6 to 42.3 percent with 70 observations, 26.4 to 36.4 percent with 332" loading="lazy" decoding="async" />
  <figcaption>The white dot is the measured share (31.4%); the bar is the range in which the true share may lie. The lower bar is what 332 observations would give if the share stayed the same.</figcaption>
</figure>

**A common trap:** calculating the error from the 70 observations you have (±10.9 points) and putting it back into the same formula. The answer is always 70, so the sample looks sufficient. Choose the target error **before** you observe.

**Running is not enough.** This step takes 38 seconds per part, while the slowest step of the line takes 389. With one person per station, the machine only needs to run about 10% of the time to keep up. If it runs 69%, it is either doing other work too or piling up parts that the next steps cannot use. Work sampling cannot tell these apart; next to "running", write down **what it is running for**. The [line balancing guide](/en/guides/yamazumi-line-balancing/) works through the whole line.

**Related methods:** For short, repetitive cycles a [time study](/en/guides/time-study/) fits better; postures can be coded with [OWAS](/en/guides/owas-method/) using the same sampling logic; when waiting dominates, look for the cause with a [fishbone and 5 Whys](/en/guides/fishbone-5-whys/).

## Common mistakes

- **Observing at regular intervals.** They may coincide with the rhythm of the job and bias the result.
- **Vague categories.** If observers draw the line between "working" and "waiting" differently, the shares change.
- **Generalising from one day.** Cover different weekdays and shifts.
- **Reading small differences from few observations.** 19% against 22% means nothing if the interval is ±4 points.

## Frequently asked questions

**How many observations are enough?** It depends on the target error. If you know nothing about the share, start with 385 for ±5 points.

**Should people be told?** Yes. Say at the start that you are looking at the flow of work and not at individuals, and leave names off the sheet. Secret observation damages trust and may break privacy rules.

**Can work sampling give a standard time?** It can, indirectly: you also need the working time, the rating and the number of units produced. For short, repetitive work a [time study](/en/guides/time-study/) is more accurate.

**Is every idle moment waste?** No. A machine operator who seems to be waiting may be watching the machine. Build the categories so that they show the difference.

## Work sampling from video

Being on the shop floor at random moments all day is hard. From video, the moments are drawn at random from the recording and you classify each one with a key. [Video Work Study](https://zaman-etudu.ysfdurak.com/?lang=en) works out the shares, the confidence intervals and the number of observations needed for your target error.
