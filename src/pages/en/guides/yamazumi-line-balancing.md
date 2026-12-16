---
layout: ../../../layouts/Guide.astro
title: "Yamazumi chart and line balancing: meaning, calculator and worked example"
description: "What a Yamazumi chart means and how to balance a line: balance efficiency calculator, takt time, minimum stations and a packing line raised from 164 to 257 cartons an hour."
updated: "2026-12-16"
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

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/hat-dengeleme/koli-bantlama.webp" width="1200" height="900" alt="Worker taping a carton at a warehouse packing table" loading="lazy" decoding="async" />
  <figcaption>On a packing line, the closer each station's load is to takt, the better balanced the line is.</figcaption>
</figure>

## Line balance calculator

<div class="ka" data-hesap="hat"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

## The basic calculations

> Takt time = Available time ÷ Demand
>
> Minimum number of stations = ⌈ Total work content ÷ Takt time ⌉
>
> Balance efficiency = Total work content ÷ (Number of stations × Largest station load)

At 100% balance efficiency every station carries the same load. The lower the efficiency, the more waiting is built into the line. The gap to 100% is the **balance loss**.

## Worked example: a four-person packing line

Takt time is 14 seconds. The standard time of each step was measured with a time study:

<div class="table-wrap" role="region" aria-label="Packing line steps and standard times" tabindex="0">

| Order | Step | Time (s) |
| --- | --- | --- |
| 1 | Erect carton | 6 |
| 2 | Pick items | 7 |
| 3 | Place items | 8 |
| 4 | Check | 5 |
| 5 | Tape | 9 |
| 6 | Label | 5 |
| 7 | Palletise | 8 |
| | **Total** | **48** |

</div>

> Minimum stations = ⌈ 48 ÷ 14 ⌉ = ⌈ 3.43 ⌉ = **4**

### Current allocation

<div class="table-wrap" role="region" aria-label="Current allocation" tabindex="0">

| Person | Steps | Load (s) |
| --- | --- | --- |
| 1 | Erect carton, pick | 13 |
| 2 | Place, check, tape | **22** |
| 3 | Label | 5 |
| 4 | Palletise | 8 |

</div>

Person 2 carries 22 seconds against a 14-second takt. The line can only release a carton every 22 seconds: **about 164 cartons an hour**, while demand is about 257. Persons 3 and 4 spend most of each cycle waiting.

> Balance efficiency = 48 ÷ (4 × 22) ≈ **55%**

## Reading a Yamazumi chart

Each column is one station or person; its blocks are the steps assigned to it, stacked in order. A horizontal **takt line** is drawn across the chart:

- A column above the line is a bottleneck.
- A column far below the line is spare capacity.
- If one block alone is taller than takt, no allocation can fix it; that step has to be shortened or split.

Colour the blocks as value-adding (VA), necessary but non-value-adding (NNVA) and waste (NVA), and the chart also shows where improvement will pay off. It is a good tool for a team discussion: everyone can see why a step should move.

<figure class="rehber-gorsel">
  <a href="/img/rehber/hat-dengeleme/vze-yamazumi-en.webp" title="Open full size"><img src="/img/rehber/hat-dengeleme/vze-yamazumi-en.webp" width="1400" height="619" alt="Video Work Study Yamazumi chart: three stations against a 6-second takt; station 2 with the picking step at 6.9 seconds is over takt, balance efficiency 68.8%" loading="lazy" decoding="async" /></a>
  <figcaption>The line-balancing screen of Video Work Study (demo study, synthetic data). The dashed line is takt. Station 2 is over takt because one step, picking, is longer than takt on its own. Scanning is done during picking (concurrent), so it is not added to the load.</figcaption>
</figure>

## Rebalancing

Keeping the order of the steps, give each person steps until the next one would push them over takt:

<div class="table-wrap" role="region" aria-label="Rebalanced allocation" tabindex="0">

| Person | Steps | Load (s) |
| --- | --- | --- |
| 1 | Erect carton, pick | 13 |
| 2 | Place, check | 13 |
| 3 | Tape, label | 14 |
| 4 | Palletise | 8 |

</div>

- The most loaded station is now 14 seconds: the line meets takt at **about 257 cartons an hour**.
- Balance efficiency = 48 ÷ (4 × 14) ≈ **86%**.
- Person 4 has 6 seconds of spare capacity per cycle, which can be filled with material supply or fetching empty pallets.

With the same four people, output rises by about **57%**.

## When rebalancing is not enough

- **A step longer than takt** cannot be fitted by any allocation. Improve it (method, tool, layout) or split it across two parallel stations.
- **Precedence constraints.** The check has to happen before taping; balancing must respect the order in which steps can be done.
- **Different speeds between people.** If operators work at very different paces, standard times do not reflect reality. Training and standard work come first.

## Common mistakes

- **Balancing with estimated times.** Balancing is only as good as the measured times behind it.
- **Forgetting occasional work.** A pallet change every 10 cartons adds a tenth of its time to every cycle.
- **Looking at the average load.** The line runs at the speed of its most loaded station, not the average.

## Drawing the Yamazumi in an app

[Video Work Study](https://zaman-etudu.ysfdurak.com/?lang=en) times the steps from video, spreads occasional work over the cycle, draws the Yamazumi chart against takt and distributes the steps to stations automatically. It also reports balance efficiency, balance loss and the minimum number of stations. The calculations in this guide follow the same balancing rules.
