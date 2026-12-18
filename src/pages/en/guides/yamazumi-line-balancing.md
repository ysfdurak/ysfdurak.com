---
layout: ../../../layouts/Guide.astro
title: "Yamazumi chart and line balancing: meaning, calculator and worked example"
description: "What a Yamazumi chart means and how to balance a line: calculator, takt time, balance efficiency and a real 13-step sewing line, with a free Excel worksheet."
updated: "2026-12-17"
image: "/img/video-zaman-etudu/og.jpg"
topic: "Yamazumi & balance efficiency"
group: "time-study"
alt: "/tr/rehber/hat-dengeleme-yamazumi/"
tool:
  name: "Video Work Study"
  cta: "Time each step from video, see the Yamazumi chart against takt and let the app distribute the work to stations."
  url: "https://zaman-etudu.ysfdurak.com/?lang=en"
  project: "/en/projects/video-zaman-etudu/"
  shot: "/img/video-zaman-etudu/yamazumi-en.webp"
---

**Short answer:** Line balancing means sharing the steps of a job between stations or people so that no one's load exceeds the **takt time** and the loads are as even as possible. The most loaded station sets the speed of the whole line. A station loaded above takt is a **bottleneck**: the line cannot keep up with demand. Stations loaded far below takt spend part of every cycle waiting. A **Yamazumi chart** (from the Japanese for "stack up") shows each station's steps as stacked blocks against a takt line, so the imbalance is visible at a glance.

## Line balance calculator

<div class="ka" data-hesap="hat"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> an Excel sheet that works out takt, load per person and balance efficiency, and a PDF to fill in by hand. Both include the case from this guide as a completed example. <a class="btn kucuk" href="/dosya/line-balancing-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/line-balancing-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## The basic calculations

> Takt time = Available time ÷ Demand

> Minimum number of stations = ⌈ Total work content ÷ Takt time ⌉

> Balance efficiency = Total load ÷ (Number of people × Largest load)

At 100% balance efficiency everyone carries the same load. The lower the efficiency, the more waiting is built into the line. The gap to 100% is the **balance loss**.

| Term | What it tells you | Who sets it |
| --- | --- | --- |
| **Takt time** | How often the customer wants a unit | Demand |
| **Cycle time** | How often the line finishes a unit | The busiest station |
| **Work content** | Total seconds of work in one unit | The method |

If the cycle is longer than takt, the line misses demand. If it is much shorter, the line either overproduces or waits.

## Case study: a 13-step sewing line

A textile workshop sews a dress in 13 steps. The rest of this guide balances that line step by step. Here is where each number comes from:

| Data | Value | Source |
| --- | --- | --- |
| Step times | 20 readings per step | Measured |
| Standard time | Mean × 1.08 × 1.15 (rating 108%, allowance 15%) | Calculated from the readings |
| Working day | 09:00–17:00 | Study record |
| People | 1 per step | Study record |
| Breaks | 30 minutes | **Assumed for the example** |
| Daily demand | 220 dresses | **Assumed for the example**; varies by model |

### 1. Find takt and the minimum number of people

Net time is 450 minutes, or 27,000 seconds:

> Takt = 27,000 ÷ 220 ≈ **123 seconds**

The 13 steps add up to 1,770 seconds:

> Minimum people = ⌈ 1,770 ÷ 123 ⌉ = ⌈ 14.4 ⌉ = **15**

This is a lower limit: it assumes that anyone can do any step. Real lines usually need a few more, and step 5 shows why.

### 2. Map the order of work

For each step, ask what has to be finished first, and follow the part on a **process flow chart**. It shows the steps and also what happens between them:

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <a href="/img/rehber/en/case-flow.svg" title="Open full size"><img src="/img/rehber/en/case-flow.svg" width="560" height="698" alt="Process flow chart of the sewing line: 13 operations from pressing to the badge, a transport between each pair and one inspection at the end; delays and storage were not recorded" loading="lazy" decoding="async" /></a>
  <figcaption>Circle: operation. Arrow: transport. Square: inspection. D: delay. Inverted triangle: storage. The line is the route of the part.</figcaption>
</figure>

- **The order is a single chain.** Every step waits for the one before it.
- **13 operations need 12 transports.** After each step someone carries the parts to the next station. Nobody timed these moves.
- **The only separate inspection is at the very end.** Operators look over their own seams, but a mistake in an early step may not be caught until step 13.
- **The delay column shows a question mark.** Work was seen piling up between stations, but nobody counted how much or where. That is the first gap to fill on the shop floor.

Then ask a second question: **which steps can the same person do?** This line has three kinds of work:

| Work | Steps | Can it be combined? |
| --- | --- | --- |
| Pressing | Step 1 | No |
| Marking | Step 2 | No |
| Sewing | Steps 3–13 | Yes, among sewing operators |

The presser does not sew and the sewing operators do not mark. Sewing steps can be shared between sewing operators.

### 3. See the bottleneck

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/case-stations.svg" width="560" height="566" alt="Standard times of the 13 stations: attaching the waist casing takes 389 seconds; with a second machine it drops to 207 and closing the side seams, at 263 seconds, becomes the longest" loading="lazy" decoding="async" />
  <figcaption>Standard time per station in seconds. Once the red bar shrinks, the blue bar sets the pace.</figcaption>
</figure>

Four steps are over takt: the waist casing (389 s), the side seams (263 s), the badge (219 s) and pressing (199 s). The slowest sets the pace: one dress every 389 seconds, or **69 a day**, against a demand of 220.

**Do not confuse capacity with demand.** The 69 comes from the step times and the number of people: it is what the line can do. The 220 comes from orders: it is what the customer wants. Takt is calculated from demand, so without demand there is no takt.

> Balance efficiency = 1,770 ÷ (13 × 389) ≈ **35%**

About two thirds of the time of 13 people goes into waiting.

### 4. Is a second machine enough?

The obvious fix is a second machine on the waist casing. It was tried and timed: a part came out every 207 seconds instead of 389, so the step ran about 88% faster. **Does the line run 88% faster too?**

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/case-gain.svg" width="560" height="206" alt="With a second machine the waist casing step runs 88 percent faster and the whole line 48 percent faster" loading="lazy" decoding="async" />
  <figcaption>One investment, two different gains. The second bar is the one to decide on.</figcaption>
</figure>

No. Once the waist casing speeds up, the side seams become the slowest step:

| Situation | Bottleneck | Per day |
| --- | --- | --- |
| Today | Waist casing, 389 s | 69 |
| Second machine on the waist casing | Side seams, 263 s | 102 |
| Second person on the side seams as well | Badge, 219 s | 123 |

Solve one bottleneck and the next appears, and 220 is still far away. Look at the whole line at once instead of chasing bottlenecks one by one, and judge an investment by what the **line** gains.

### 5. Combine first, then add people

1. Keep pressing and marking separate.
2. Combine short sewing steps that follow each other. If combining saves no one, leave them alone.
3. Give each station enough people to meet takt:

> People needed = ⌈ Station time ÷ Takt ⌉

| Station | Time (s) | People | Per person (s) |
| --- | --- | --- | --- |
| Pressing | 199 | 2 | 99 |
| Marking | 113 | 1 | 113 |
| **Label + first shoulder** | 99 | 1 | 99 |
| **Neck binding + second shoulder + sleeve binding** | 237 | 2 | 118 |
| **Side seams + hem** | 324 | 3 | 108 |
| Join casing ends | 97 | 1 | 97 |
| Waist casing | 413 | 4 | 103 |
| Backtack sleeves | 93 | 1 | 93 |
| Badge | 219 | 2 | 110 |

**Combine the work, not the measurements.** Each of the 13 steps was timed on its own. The time of a combined station is the sum of those separate times: side seams 263 + hem 61 = 324 seconds. Once the new layout is running, time each step again, because moving from one job to the other can add time.

The waist casing shows 413 seconds because two machines together released a part every 207 seconds: 2 × 207 of work per part. The second machine did not quite halve the time, so the plan uses the measured value.

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/case-yamazumi.svg" width="560" height="602" alt="Yamazumi chart of the line after sharing the sewing steps: nine stations with 93 to 118 seconds per person, all below the 123-second takt" loading="lazy" decoding="async" />
  <figcaption>Yamazumi chart, load per person. Blue bars are combined sewing steps; ×3 means three people. No bar crosses the takt line.</figcaption>
</figure>

| Measure | Before | After |
| --- | --- | --- |
| People on the line | 13 | 17 |
| Busiest person | 389 s | 118 s |
| Daily output | 69 | 228 |
| Output per person | 5.3 | 13.4 |
| Balance efficiency | 35% | 89% |

Four more people, 3.3 times the output: they go to the steps that hold the line up, and people who used to wait get a second job.

<figure class="rehber-gorsel">
  <a href="/img/rehber/formlar/line-balancing-worksheet.webp" title="Open full size"><img src="/img/rehber/formlar/line-balancing-worksheet.webp" width="1060" height="703" alt="Completed line balancing worksheet: the station of each of the 13 steps, and the people and load per person of nine stations" loading="lazy" decoding="async" /></a>
  <figcaption>The same plan on the worksheet. In Excel, change the demand, a station number or the number of people and the loads update.</figcaption>
</figure>

**What did combining save?** Without it, the same demand would take 20 people. Tacking the first shoulder takes 38 seconds, so its operator alone would wait for two thirds of every takt. Three combinations do the work of three people.

### 6. What if demand changes?

Daily quantity depends on the model. The same stations at three levels of demand:

| Demand | Takt | People | Output | Balance efficiency |
| --- | --- | --- | --- | --- |
| 110 | 245 s | 11 | 114 | 69% |
| **220** | **123 s** | **17** | **228** | **89%** |
| 330 | 82 s | 27 | 332 | 82% |

Three times the demand does not need three times the people, but the best combination may also differ at each level. Recalculate when the model changes; in the Excel worksheet, changing the demand is enough.

**Limits of this calculation:**

- The result is calculated and has **not been tried on the line**.
- Two machines were timed on the waist casing; three and four are assumed to run at the same rate. People added elsewhere are assumed to work at the same pace.
- A sewing operator with two steps has to know both, and the machines have to stand side by side. If the steps need different machines, choose the combinations accordingly.
- Every added person needs a machine and space. The person carrying parts already struggled to keep up; with more output, transport may be the next bottleneck.

## How to read a Yamazumi chart

Each bar is one station or person; its blocks are the steps assigned to it, stacked in order. A **takt line** is drawn across the chart:

- **A bar over the line** is a bottleneck.
- **A bar far below the line** is spare capacity.
- **The size of the blocks** shows which step could move. The other person has to be able to do it.

Colour the blocks as value-adding (VA), necessary but non-value-adding (NNVA) and waste (NVA), and the chart also shows where improvement will pay off.

## Many steps: ranked positional weight

Grouping 11 sewing steps by eye was easy. With more steps, and steps that do not wait for each other, this method (Helgeson and Birnie) tells you which to assign first:

1. Find each step's weight: its own time plus the time of every step that has to follow it.
2. Sort the steps from the largest weight to the smallest.
3. Give the next step to the open station if its predecessors are done and it fits within takt. If it does not fit, try the next eligible step.
4. When nothing fits, open a new station.

It is quick and gives a good starting point, but it does not guarantee the best answer. Go through the result with the people who do the work.

## What to check on the shop floor first

1. **Is the flow right?** See whether a step can be removed, combined or moved. Then follow the part. In this workshop some consecutive stations were far apart, and a machine added to a poor flow only speeds up the poor flow.
2. **How many people and machines does each station have?** What matters is how often a part leaves the station, not how long the step takes.
3. **Who knows a second job?** If a waiting operator can do the next step, the line speeds up without adding anyone. If not, plan the training first.
4. **Where does work pile up, and how much?** Here parts were moved in uncounted piles, and work piled up even at a quick 38-second step, which points to the way parts are moved ([see the fishbone analysis](/en/guides/fishbone-5-whys/#case-study-why-does-work-pile-up-on-the-line)). Try smaller batches and a limit on work in progress before buying a machine.
5. **Are there enough readings?** 20 readings were enough for 10 of the 13 steps and too few for 3. The [time study guide](/en/guides/time-study/#case-study-are-20-readings-enough) explains why.

**Related methods:** Measure the step times with a [time study](/en/guides/time-study/) first; when the bottleneck has an unclear cause, work through it with a [fishbone and 5 Whys](/en/guides/fishbone-5-whys/). To plan the line change itself as a project with uncertain task durations, see [Monte Carlo schedule risk](/en/guides/monte-carlo-project-schedule/).

## Common mistakes

- **Balancing with estimated times.** Balancing is only as good as the measured times behind it.
- **Forgetting occasional work.** A thread change every 10 dresses adds a tenth of its time to every dress.
- **Looking at the average load.** The line runs at the speed of its busiest station, not the average.

## Frequently asked questions

**What is a good balance efficiency?** There is no single number. Aiming for 100% is risky too: when every station is full, one small delay stops the whole line. Meet takt first, then raise the efficiency.

**Is a bottleneck the same as a constraint?** The slowest station is the bottleneck of the line. The whole system may be limited by something outside it, such as material, orders or approvals. Balancing the line will not raise output then.

**When should a line be rebalanced?** When demand (and so takt), the product mix, the method or the number of people changes.

**Is it a way to cut jobs?** The aim is to share the load fairly and make waiting visible. The time it frees can go into material supply, quality checks or improvement.

## Drawing the Yamazumi in an app

[Video Work Study](https://zaman-etudu.ysfdurak.com/?lang=en) times the steps from video, spreads occasional work over the cycle, draws the Yamazumi chart against takt and distributes the steps to stations automatically. It also reports balance efficiency, balance loss and the minimum number of stations.

<figure class="rehber-gorsel">
  <a href="/img/rehber/hat-dengeleme/vze-yamazumi-en.webp" title="Open full size"><img src="/img/rehber/hat-dengeleme/vze-yamazumi-en.webp" width="1400" height="619" alt="Video Work Study Yamazumi chart: three stations against a 6-second takt; station 2 with the picking step at 6.9 seconds is over takt, balance efficiency 68.8%" loading="lazy" decoding="async" /></a>
  <figcaption>The line-balancing screen of Video Work Study (demo study, synthetic data). The dashed line is takt. Station 2 is over takt because one step, picking, is longer than takt on its own. Scanning is done during picking (concurrent), so it is not added to the load.</figcaption>
</figure>
