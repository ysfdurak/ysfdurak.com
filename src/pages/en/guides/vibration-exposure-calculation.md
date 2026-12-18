---
layout: ../../../layouts/Guide.astro
title: "Daily vibration exposure A(8): hand-arm and whole-body, with real data"
description: "How to calculate daily vibration exposure A(8) for hand-arm and whole-body vibration: action and limit values, NIOSH forklift measurements, HSE tool values and what the controls achieve."
updated: "2026-12-18"
image: "/img/durus/og.jpg"
topic: "Vibration exposure"
group: "ergonomics"
alt: "/tr/rehber/titresim-maruziyeti-hesaplama/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Enter the vibration and daily time for each tool or vehicle; A(8), the action and limit values and the largest contribution are worked out for you."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh-en.webp"
---

**Short answer:** The daily effect of vibration comes down to one number: **daily vibration exposure, A(8)**, the vibration spread evenly over an 8-hour day. Directive 2002/44/EC sets separate values for two kinds of vibration: **hand-arm vibration, action value 2.5 m/s² and limit value 5 m/s²; whole-body vibration, action value 0.5 m/s² and limit value 1.15 m/s²**.

> A(8) = a × √(T ÷ 8)

a is the frequency-weighted acceleration (m/s²) and T the time actually spent exposed to it during the day (hours). With several sources, work out A(8) for each and add the squares:

> A(8) = √( A₁(8)² + A₂(8)² + … )

## Hand-arm and whole-body vibration

| | Hand-arm vibration | Whole-body vibration |
| --- | --- | --- |
| Where it comes from | Hand-held tools: grinders, drills, breakers, impact wrenches | Vehicles you sit or stand on: forklifts, earth-moving machines, trucks |
| What it causes | White finger, numbness, damage to blood vessels and nerves, carpal tunnel | Low back pain, spinal damage |
| Which acceleration? | Vibration total value of the three axes (a_hv) | Highest axis: 1.4·ax, 1.4·ay or az |
| Action / limit value | 2.5 / 5 m/s² | 0.5 / 1.15 m/s² |

**Time means trigger time.** Count the time the tool is running and in contact with the hand, not the time it is held. People usually overestimate it, so time a few jobs with a stopwatch and scale up to the shift.

**Time and magnitude do not weigh the same.** A(8) rises in step with the acceleration but only with the square root of the time. Halving the vibration halves A(8); to get the same effect from time alone you would have to cut it to a quarter.

## Real measurements: forklift operators (whole body)

NIOSH, the US National Institute for Occupational Safety and Health, measured seat vibration of forklift operators at two manufacturing plants and published the results in a public report ([HHE 2012-0182-0208-3300](https://stacks.cdc.gov/view/cdc/172365)). They used a seat-pad accelerometer to ISO 2631-1. The report gives the vertical axis (z) only:

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Plant | Operators | Mean az | Lowest – highest | Daily driving |
| --- | --- | --- | --- | --- |
| A (fibreglass insulation) | 8 | 0.63 m/s² | 0.42 – 1.27 m/s² | 8.5 – 10 h |
| B (clothes dryers) | 10 | 0.72 m/s² | 0.56 – 0.92 m/s² | 7.5 – 8 h |

</div>

With these values:

- **Plant B, average operator, 8 h:** 0.72 × √(8/8) = **0.72 m/s²**, above the action value of 0.5 and below the limit of 1.15.
- **Plant A, average operator, 10 h:** 0.63 × √(10/8) ≈ **0.70 m/s²**, above the action value.
- **Plant A, highest operator:** 1.27 m/s² gives 1.31 over 8.5 h and **1.42 m/s²** over 10 h, above the limit value.

Because only the z axis is reported, these are lower bounds: the directive uses the highest axis and multiplies the side axes by 1.4. The difference of more than two to one between operators doing the same job at the same plant is a lesson too: vehicle, seat adjustment, floor and driving style vary. Do not measure one operator and apply the result to everyone.

## What the controls achieve: forklifts

In one study, five forklift drivers did the same 10-minute order-picking task under different conditions, and vibration was measured each time ([Motmans, 2012](https://doi.org/10.3233/WOR-2012-0484-2476)):

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Control | Before | After | Reduction |
| --- | --- | --- | --- |
| New flat concrete instead of uneven concrete | 1.14 m/s² | 0.69 m/s² | 39% |
| Speed limit 8 km/h instead of 15 km/h | 1.05 m/s² | 0.78 m/s² | 26% |
| Air suspension seat instead of mechanical | 1.02 m/s² | 0.80 m/s² | 22% |

</div>

None of the controls brought vibration below the action value on its own; all three together did. In a warehouse the floor is usually the first place to look: joints, potholes and ramp transitions.

## Worked example: what 15 minutes do to hand-arm vibration

Take a maintenance technician's day. The vibration values are the initial values HSE publishes for a first risk assessment ([HSE, vibration risk assessment](https://www.hse.gov.uk/vibration/hav/advicetoemployers/assessrisks.htm)); **the times are our assumption**.

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Tool | Vibration (HSE initial value) | Trigger time | Partial A(8) | Share of the day |
| --- | --- | --- | --- | --- |
| Angle grinder, flap disc | 4 m/s² | 2 h | 2.00 m/s² | 15% |
| Drill | 5 m/s² | 1 h | 1.77 m/s² | 12% |
| Pneumatic breaker | 25 m/s² | 15 min | 4.42 m/s² | 73% |

</div>

> A(8) = √( 2.00² + 1.77² + 4.42² ) ≈ **5.16 m/s²**

That is **above the limit value of 5 m/s²**. Three quarters of the day's vibration comes from 15 minutes on the breaker. A 25 m/s² breaker on its own reaches the action value in about 5 minutes and the limit in 19. Moving the breaking to another method or another day does far more than cutting grinding time: without the breaker the day comes to **2.67 m/s²**.

Manufacturers' declared values are measured in a laboratory, and HSE warns that some may underestimate workplace vibration substantially. Use a value that matches how the tool is really used, or measure.

## Order of controls

1. **Reduce at source:** a lower-vibration tool or method, tool maintenance (balance, sharp bits), a smooth floor and an air suspension seat for forklifts.
2. **Reduce time:** rotate the work and spread vibrating tasks across the day and across people.
3. **Grip and posture:** supports and balancers that carry the tool's weight, less grip force; adjust the forklift seat to the driver.
4. **Health surveillance:** regular checks for workers above the action value. Anti-vibration gloves do little and are never the only control.

**Related methods:** Work out [noise exposure](/en/guides/noise-exposure-calculation/) on the same walk round; most vibrating tools are noisy too. Take the results into a [Fine-Kinney](/en/guides/fine-kinney-risk-assessment/) risk assessment, and score the forklift driver's posture with [REBA](/en/guides/reba-assessment/).

## Common mistakes

- **Counting the time the tool is held as trigger time.** It overstates A(8); observe the real trigger time.
- **Adding A(8) values directly.** 2 and 2 m/s² make √8 ≈ 2.83 m/s², not 4.
- **Looking at the z axis only.** For whole-body vibration the side axes are multiplied by 1.4; in vehicles that turn and jolt sideways the highest axis can be a side axis.
- **Trusting the declared value without question.** Real use, a worn bit or hard material can multiply the vibration.
- **Treating gloves as the answer.** Anti-vibration gloves cut some high-frequency vibration, not the main part of hand-arm vibration.

## Doing it in the app

[Duruş](https://durus.ysfdurak.com/en/) lets you enter each tool or vehicle of the day, calculates A(8), compares it with the action and limit values and shows the largest contribution. It also tells you how many minutes of that source alone reach the action and limit values. The calculations in this guide use the same formula as Duruş.
