---
layout: ../../../layouts/Guide.astro
title: "NIOSH lifting equation: free RWL and lifting index calculator, worksheet and example"
description: "Free NIOSH lifting equation calculator and worksheet (Excel, PDF): RWL, lifting index, the six multipliers, the full frequency table and a warehouse example."
updated: "2026-12-26"
image: "/img/durus/og.jpg"
topic: "NIOSH RWL & LI"
group: "ergonomics"
alt: "/tr/rehber/niosh-kaldirma-denklemi/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Enter the measurements and get RWL, LI and the multiplier that hurts most; try a scenario before you change anything on the floor."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/analiz-en.webp"
---

**Short answer:** The revised NIOSH lifting equation calculates a **recommended weight limit (RWL)** for a two-handed lifting task. It starts from a load constant of 23 kg (51 lb) and reduces it with six multipliers that describe the conditions of the lift. The load actually lifted divided by the RWL is the **lifting index (LI)**. An LI of 1 or less is considered acceptable for most healthy workers; every value above 1 means increased risk of low back injury.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/niosh/koli-tasiyan-calisan.webp" width="1200" height="800" alt="Warehouse worker carrying a carton along an aisle" loading="lazy" decoding="async" />
  <figcaption>The same 12 kg carton can be acceptable or risky depending on where it is lifted from and how often. NIOSH scores the weight together with its conditions.</figcaption>
</figure>

> RWL = 23 kg × HM × VM × DM × AM × FM × CM
>
> LI = Load ÷ RWL

## NIOSH lifting calculator

<div class="ka" data-hesap="niosh"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> a one-page NIOSH form with measurement drawings, and an Excel version of the same form. Enter the measurements; the multipliers, RWL and LI fill in by themselves. <a class="btn kucuk" href="/dosya/niosh-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/niosh-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## When to use it

- Two-handed lifting and lowering in front of the body, done smoothly, with good footing.
- When the question is not just "is 12 kg heavy?" but "is 12 kg heavy **in these conditions**?"

It is not designed for one-handed lifts, lifting while seated, pushing and pulling, or carrying over a distance. For those, use the [Key Indicator Method (KIM)](/en/guides/kim-lifting-holding-carrying/) or the Liberty Mutual (Snook) tables or the German KIM methods.

## The six multipliers

Each multiplier is between 0 and 1. It equals 1 when the condition is ideal and gets smaller as the condition gets worse.

<div class="table-wrap" role="region" aria-label="The six NIOSH multipliers" tabindex="0">

| Multiplier | What is measured | Metric (cm) | Imperial (in) | Ideal |
| --- | --- | --- | --- | --- |
| HM · Horizontal | Distance from the midpoint between the ankles to the hands (H) | 25 ÷ H | 10 ÷ H | H ≤ 25 cm (10 in) |
| VM · Vertical | Height of the hands above the floor (V) | 1 − 0.003 × \|V − 75\| | 1 − 0.0075 × \|V − 30\| | V = 75 cm (30 in), knuckle height |
| DM · Distance | Vertical travel between origin and destination (D) | 0.82 + 4.5 ÷ D | 0.82 + 1.8 ÷ D | D ≤ 25 cm (10 in) |
| AM · Asymmetry | Trunk twist angle (A, degrees) | 1 − 0.0032 × A | same | 0° |
| FM · Frequency | Lifts per minute and total duration | NIOSH frequency table | same | Occasional, short duration |
| CM · Coupling | Handles and shape of the object | Good 1.00 · Fair 0.95 (1.00 if V ≥ 75 cm) · Poor 0.90 | same | Crate with handles |

</div>

Limits: if H is over 63 cm (25 in), V over 175 cm (70 in), D over 175 cm (70 in) or A over 135°, the multiplier becomes 0. That means the task is outside the range the equation covers and should be redesigned.

### Frequency multiplier (FM) table

Read FM from the lifts per minute, the total duration and the hand height (V, cm). Above 15 lifts a minute FM is 0.

The duration class depends not only on the lifting time but also on the **recovery time** that follows it. Recovery means light work or rest after the lifting:

- **Up to 1 hour:** at least 1.2 times the lifting time (54 minutes after 45 minutes of lifting).
- **1–2 hours:** at least 0.3 times the lifting time (36 minutes after 2 hours).
- **2–8 hours:** no extra condition beyond normal breaks.

If recovery is shorter, add the lifting periods together and use the longer class. Do not use the 1-hour class for someone who lifts all day with short breaks: at 4 lifts a minute FM is 0.45, not 0.84.

<div class="table-wrap" role="region" aria-label="NIOSH frequency multiplier" tabindex="0">

| Lifts/min | ≤ 1 h, V < 75 | ≤ 1 h, V ≥ 75 | 1–2 h, V < 75 | 1–2 h, V ≥ 75 | 2–8 h, V < 75 | 2–8 h, V ≥ 75 |
| --- | --- | --- | --- | --- | --- | --- |
| ≤ 0.2 | 1.00 | 1.00 | 0.95 | 0.95 | 0.85 | 0.85 |
| 0.5 | 0.97 | 0.97 | 0.92 | 0.92 | 0.81 | 0.81 |
| 1 | 0.94 | 0.94 | 0.88 | 0.88 | 0.75 | 0.75 |
| 2 | 0.91 | 0.91 | 0.84 | 0.84 | 0.65 | 0.65 |
| 3 | 0.88 | 0.88 | 0.79 | 0.79 | 0.55 | 0.55 |
| 4 | 0.84 | 0.84 | **0.72** | 0.72 | 0.45 | 0.45 |
| 5 | 0.80 | 0.80 | 0.60 | 0.60 | 0.35 | 0.35 |
| 6 | 0.75 | 0.75 | 0.50 | 0.50 | 0.27 | 0.27 |
| 7 | 0.70 | 0.70 | 0.42 | 0.42 | 0.22 | 0.22 |
| 8 | 0.60 | 0.60 | 0.35 | 0.35 | 0.18 | 0.18 |
| 9 | 0.52 | 0.52 | 0.30 | 0.30 | 0.00 | 0.15 |
| 10 | 0.45 | 0.45 | 0.26 | 0.26 | 0.00 | 0.13 |
| 11 | 0.41 | 0.41 | 0.00 | 0.23 | 0.00 | 0.00 |
| 12 | 0.37 | 0.37 | 0.00 | 0.21 | 0.00 | 0.00 |
| 13 | 0.00 | 0.34 | 0.00 | 0.00 | 0.00 | 0.00 |
| 14 | 0.00 | 0.31 | 0.00 | 0.00 | 0.00 | 0.00 |
| 15 | 0.00 | 0.28 | 0.00 | 0.00 | 0.00 | 0.00 |

</div>

## Worked example: from a low pallet to a conveyor

A worker picks a 12 kg carton without handles from a pallet 15 cm above the floor and places it on a conveyor 75 cm high. The carton is 40 cm in front of the ankles and the worker twists 30° to pick it up. Four lifts per minute, for one to two hours in total.

<div class="table-wrap" role="region" aria-label="Multipliers for the example" tabindex="0">

| Multiplier | Calculation | Value |
| --- | --- | --- |
| HM | 25 ÷ 40 | 0.63 |
| VM | 1 − 0.003 × \|15 − 75\| | 0.82 |
| DM | 0.82 + 4.5 ÷ 60 | 0.89 |
| AM | 1 − 0.0032 × 30 | 0.90 |
| FM | 4 lifts/min, 1–2 hours, V < 75 cm | 0.72 |
| CM | Fair coupling, V < 75 cm | 0.95 |

</div>

> RWL = 23 × 0.63 × 0.82 × 0.89 × 0.90 × 0.72 × 0.95 ≈ **6.5 kg**
>
> LI = 12 ÷ 6.5 ≈ **1.84**

In these conditions the recommended limit is 6.5 kg and the carton weighs almost twice that. **The risk is increased and the task should be improved.**

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/niosh/durus-niosh-sonuc-en.webp" title="Open full size"><img src="/img/rehber/niosh/durus-niosh-sonuc-en.webp" width="1400" height="467" alt="Duruş NIOSH result: lifting index 1.84, increased risk; HM 0.63, VM 0.82, DM 0.89, AM 0.90, FM 0.72, CM 0.95; RWL 6.52 kg" loading="lazy" decoding="async" /></a>
  <figcaption>The example in Duruş: RWL 6.52 kg and LI 1.84, with every multiplier shown so you can see which condition costs the most.</figcaption>
</figure>

## How to read the lifting index

<div class="table-wrap" role="region" aria-label="Lifting index interpretation" tabindex="0">

| Lifting index | Interpretation |
| --- | --- |
| LI ≤ 1 | Acceptable for most healthy workers |
| 1 < LI ≤ 2 | Increased risk; improvement recommended |
| 2 < LI ≤ 3 | Increased risk; improvement needed |
| LI > 3 | High risk; redesign the task |

</div>

NIOSH itself only states that the risk rises above LI 1. The bands above are a common practical reading used to set priorities.

## Which multiplier to fix first

The smallest multiplier is the condition that raises the risk most. In the example the lowest values are **HM (0.63)**, **FM (0.72)** and **VM (0.82)**. Putting the pallet on a lift table improves four multipliers at once. FM stays at 0.72, because frequency and duration do not change:

- The carton comes up to about knuckle height (72 cm) → VM 0.99
- The worker can get closer (H = 30 cm) → HM 0.83
- Origin and destination are at nearly the same height (D ≤ 25 cm) → DM 1.00
- The twist disappears → AM 1.00

> New RWL ≈ **13.0 kg**, LI = 12 ÷ 13.0 ≈ **0.92**

One change brings the task under the limit. Switching to a crate with handles lowers LI further, to about 0.88.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/niosh/durus-niosh-senaryo-en.webp" title="Open full size"><img src="/img/rehber/niosh/durus-niosh-senaryo-en.webp" width="1095" height="705" alt="Duruş scenario comparison: horizontal distance 40 to 30, hand height 15 to 72, vertical travel 60 to 25, twist 30 to 0; NIOSH lifting index 1.84 to 0.92" loading="lazy" decoding="async" /></a>
  <figcaption>The lift-table scenario in Duruş: LI drops from 1.84 to 0.92. Several options can be compared side by side before anything is bought or moved.</figcaption>
</figure>

## Second example: placing on a high shelf

In the first example the hard part was the start of the lift. When a load is placed on a shelf the hard part is usually the end: the worker reaches to seat the load and sets it down under control. The calculation is then done **for both the origin and the destination**, and the larger LI is the one that counts.

Scenario: a worker takes an 8 kg tote with handles from a cart at 75 cm and puts it on a shelf at 145 cm. On the cart the tote is 30 cm from the body, on the shelf 50 cm. No twisting, 2 lifts a minute, total duration under 1 hour.

| | Origin (cart) | Destination (shelf) |
| --- | --- | --- |
| HM | 25 ÷ 30 = 0.83 | 25 ÷ 50 = 0.50 |
| VM | V = 75 → 1.00 | 1 − 0.003 × \|145 − 75\| = 0.79 |
| DM | 0.82 + 4.5 ÷ 70 = 0.88 | 0.88 |
| AM | 1.00 | 1.00 |
| FM | 2/min, under 1 hour → 0.91 | 0.91 |
| CM | Good coupling → 1.00 | 1.00 |
| **RWL** | **15.4 kg** | **7.3 kg** |
| **LI** | 8 ÷ 15.4 = **0.52** | 8 ÷ 7.3 = **1.09** |

Looking at the origin alone, the job would seem safe. At the destination the limit falls to 7.3 kg, because the tote goes above shoulder height and moves away from the body at the same time.

The fix: the shelf position is lowered to 105 cm and the front of the rack is cleared so the worker can stand 35 cm away. At the destination HM becomes 0.71, VM 0.91 and DM 0.97; RWL rises to 13.2 kg and **LI falls to 0.61**.

**Related methods:** With many lifts and carries over a shift, [KIM lifting, holding and carrying](/en/guides/kim-lifting-holding-carrying/) fits better; for carts and pallet trucks use [KIM pushing and pulling](/en/guides/kim-pushing-pulling/); score the posture during the lift with [REBA](/en/guides/reba-assessment/).

## Common mistakes

- **Measuring at the destination.** Measurements are taken at the origin of the lift. If the placing is also demanding (for example a high shelf), assess the destination separately.
- **Squeezing different lifts into one calculation.** If one person lifts different weights from different heights, assess each task and combine them with the composite lifting index (CLI).
- **Reading LI as "the person cannot lift this".** LI is a risk indicator. Above 1, the chance of low back injury grows over time; it does not mean the lift is physically impossible.
- **Forgetting the frequency table.** Many teams calculate a single lift and miss the frequency multiplier, which is often the second-largest penalty in warehouse work.

## Doing the calculation in an app

[Duruş](https://durus.ysfdurak.com/en/) calculates the NIOSH lifting equation and the composite index for mixed tasks, ranks the weakest multipliers with a suggested control for each, and lets you test scenarios before changing the workplace. Each measurement is shown on a drawing as you enter it. Results export as a one-page Excel or PDF form. The example in this guide was checked against Duruş.

## References

- Waters, T. R., Putz-Anderson, V. and Garg, A. (1994). *Applications Manual for the Revised NIOSH Lifting Equation*. DHHS (NIOSH) Publication No. 94-110.
- Waters, T. R. et al. (1993). Revised NIOSH equation for the design and evaluation of manual lifting tasks. *Ergonomics*, 36(7), 749–776.
