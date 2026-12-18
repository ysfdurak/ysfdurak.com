---
layout: ../../../layouts/Guide.astro
title: "Key Indicator Method (KIM) for lifting and carrying: worksheet and example"
description: "Score manual lifting, holding and carrying with the Key Indicator Method (KIM-LHC 2019): rating tables, a warehouse example, risk ranges and a free worksheet."
updated: "2026-12-17"
image: "/img/durus/og.jpg"
topic: "KIM lifting"
group: "ergonomics"
alt: "/tr/rehber/kim-yontemi-kaldirma-tasima/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Fill in KIM step by step; get the scores for men and women, the risk range and the factor that adds the most."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh-en.webp"
---

**Short answer:** The Key Indicator Method (KIM) rates the physical load of manual work with a handful of indicators. It was developed by BAuA, Germany’s occupational safety and health institute, and the current version dates from 2019. For lifting, holding and carrying, you add the ratings for load, posture, working conditions and work organisation and **multiply by a time rating** based on the number of lifts per day. Men and women get separate scores. **50 or more is a substantially increased load, 100 or more a high load.**

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/owas/koli-tasima.webp" width="1200" height="800" alt="Two workers carrying boxes in a warehouse" loading="lazy" decoding="async" />
  <figcaption>KIM sums up lifting and carrying that is repeated all day in one score.</figcaption>
</figure>

<p class="form-indir"><strong>Free worksheet:</strong> a one-page KIM lifting and carrying form with posture drawings, and an Excel version of the same form. Enter the measurements and mark the rows that apply; both scores and the risk range fill in by themselves. <a class="btn kucuk" href="/dosya/kim-lifting-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/kim-lifting-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## When to use it

- Loads of 3 kg or more are lifted, held or carried by hand.
- The job is repeated many times a day. KIM takes the daily number directly into account.
- Pushing and pulling has its own form: [KIM pushing and pulling](/en/guides/kim-pushing-pulling/).

Score jobs separately if the weight, height or distance differs clearly.

## How KIM is calculated

> Risk score = time rating × (load + load handling + posture + unfavourable conditions + work organisation)

**1. Time rating**, from the number of lifts, holds or carries per day. Interpolate between the columns.

<div class="table-wrap" role="region" aria-label="KIM time rating" tabindex="0">

| Number per day (up to) | Rating |
| --- | --- |
| 5 | 1 |
| 20 | 1.5 |
| 50 | 2 |
| 100 | 2.5 |
| 150 | 3 |
| 220 | 3.5 |
| 300 | 4 |
| 500 | 5 |
| 750 | 6 |
| 1000 | 7 |
| 1500 | 8 |
| 2000 | 9 |
| 2500 | 10 |

</div>

**2. Load**, different for men and women.

<div class="table-wrap" role="region" aria-label="KIM load rating" tabindex="0">

| Effective load | Men | Women |
| --- | --- | --- |
| 3–5 kg | 4 | 6 |
| 5–10 kg | 6 | 9 |
| 10–15 kg | 8 | 12 |
| 15–20 kg | 11 | 25 |
| 20–25 kg | 15 | 75 |
| 25–30 kg | 25 | 85 |
| 30–35 kg | 35 | 100 |
| 35–40 kg | 75 | 100 |
| Over 40 kg | 100 | 100 |

</div>

Load handling: 0 with both hands and symmetrical, 2 if briefly one-handed or uneven, 4 if mostly one-handed.

**3. Posture.** The postures at pick-up and put-down are rated as a pair: 0 if both are upright, 7 if one is upright and the other deeply bent, 20 if both are squatting. All ten pairs are drawn on the form. Twisting, reaching and raised arms add up to 6 points.

**4. Unfavourable conditions.** Add what applies:

- Hand or arm at the limit of movement: 1 (sometimes) or 2 (often)
- Difficult grip: 1 or 2
- Heat, cold, draught or wetness: 1
- Little space or a poor floor: 1 or 2
- Restrictive clothing or equipment: 1
- Holding for 5–10 seconds or carrying 2–5 m: 2; longer: 5

**5. Work organisation.** 0 if heavy work alternates often with other work, 2 if rarely, 4 if hardly ever.

## Worked example: low pallet to conveyor

A worker moves 300 cartons of 12 kg per shift from a low pallet to a conveyor a few steps away, bending deeply to pick up, standing upright to put down, and twisting now and then.

| Indicator | Men | Women |
| --- | --- | --- |
| Load, 12 kg | 8 | 12 |
| Load handling, both hands | 0 | 0 |
| Posture 7 + occasional twist 1 | 8 | 8 |
| Carrying 2–5 m | 2 | 2 |
| Work organisation, rare variation | 2 | 2 |
| **Sum** | **20** | **24** |
| Time rating, 300 a day | × 4 | × 4 |
| **KIM score** | **80** | **96** |

Both scores are between 50 and 100, so overload is possible even for people of normal resilience.

**The fix:** a pallet raiser reduces the bending (posture 3, no twisting), the conveyor moves next to the pallet (no carrying), and the job is rotated (organisation 0). Men: 4 × 11 = **44**. Women: 4 × 15 = **60**. That is still above 50 for women, so the next step is a carton under 10 kg or fewer lifts per person. Both versions are filled in on the “Example” sheets of the Excel file.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/kim/durus-kim-kaldirma-en.webp" title="Open full size"><img src="/img/rehber/kim/durus-kim-kaldirma-en.webp" width="1400" height="628" alt="Duruş KIM result: men 80, women 96, risk range 3, with the calculation breakdown" loading="lazy" decoding="async" /></a>
  <figcaption>The same example in Duruş: men 80, women 96. The breakdown shows where the score comes from.</figcaption>
</figure>

## Risk ranges

| Score | Range | Meaning |
| --- | --- | --- |
| Under 20 | 1 · Low | Physical overload is unlikely |
| 20–50 | 2 · Slightly increased | Possible for less resilient people; redesign is helpful |
| 50–100 | 3 · Substantially increased | Possible for people of normal resilience; consider redesign |
| 100 or more | 4 · High | Overload is likely; redesign is necessary |

The limits are not sharp lines. Rather than debating 48 against 52, look at the indicator that adds the most.

## KIM, NIOSH or REBA?

| | KIM | NIOSH | REBA |
| --- | --- | --- | --- |
| Looks at | The load over the day | The limit for one lifting task | One posture |
| Daily number | Directly in the score | Lifts per minute and duration | Only whether it repeats |
| Men and women | Separate scores | One limit | One score |
| Carrying | Included | Not included | Not included |
| Result | Score and risk range | Recommended kg and an index | Score 1–15 |

Use KIM for the daily load, the [NIOSH lifting equation](/en/guides/niosh-lifting-equation/) to ask how light the load should be, and [REBA](/en/guides/reba-assessment/) to study one moment.

**Related methods:** For a single, well-defined lift use the [NIOSH lifting equation](/en/guides/niosh-lifting-equation/); for carts and pallet trucks use [KIM pushing and pulling](/en/guides/kim-pushing-pulling/); score the posture during the lift with [REBA](/en/guides/reba-assessment/).

## Form and source

The ratings come from BAuA’s 2019 form (KIM-LHC). The layout and drawings of the worksheet here belong to Duruş; it is not an official BAuA document. The official forms and instructions are on [BAuA’s Key Indicator Method page](https://www.baua.de/EN/Topics/Work-design/Risk-assessment/Key-indicator-method).
