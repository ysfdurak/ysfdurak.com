---
layout: ../../../layouts/Guide.astro
title: "Fine-Kinney risk assessment: calculator, scales and Excel template"
description: "Fine-Kinney risk assessment with a free calculator, scales and risk classes, a six-row worked example, a 5×5 risk matrix and an Excel and PDF template."
updated: "2026-12-22"
image: "/img/durus/og.jpg"
topic: "Fine-Kinney"
group: "ergonomics"
alt: "/tr/rehber/fine-kinney-risk-analizi/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Turn your ergonomics analyses into a Fine-Kinney or 5×5 risk table and follow up the actions."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/baslangic-en.webp"
---

**Short answer:** The Fine-Kinney method scores a hazard by multiplying three numbers:

> Risk = Probability × Frequency of exposure × Severity

Probability says how likely the harm is, frequency how often people are exposed, and severity how bad the outcome would be. Below 20 the risk is acceptable. **At 400 or more, act at once** and stop the work if needed.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/fine-kinney/forklift-raflar.webp" width="1200" height="900" alt="A worker driving a forklift between high racks" loading="lazy" decoding="async" />
  <figcaption>A forklift and pedestrians sharing an aisle is a typical warehouse hazard scored with Fine-Kinney.</figcaption>
</figure>

## Fine-Kinney calculator

<div class="ka" data-hesap="fk"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> a 40-row Excel risk table that calculates the score and class before and after controls, and a printable PDF. <a class="btn kucuk" href="/dosya/fine-kinney-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/fine-kinney-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## Scales

<div class="table-wrap" role="region" aria-label="Fine-Kinney scales" tabindex="0">

| Probability (P) | | Frequency (F) | | Severity (S) | |
| --- | --- | --- | --- | --- | --- |
| 0.2 | Practically impossible | 0.5 | Once a year or less | 1 | Minor, first aid |
| 0.5 | Conceivable but very unlikely | 1 | A few times a year | 3 | Slight, no lost days |
| 1 | Very unlikely | 2 | Monthly | 7 | Serious, lost days |
| 3 | Unusual but possible | 3 | Weekly | 15 | Very serious, long treatment |
| 6 | Quite possible | 6 | Once or a few times a day | 40 | One death |
| 10 | Almost certain | 10 | Continuous, more than hourly | 100 | Several deaths |

</div>

## Risk classes

| Risk score | Class | What to do |
| --- | --- | --- |
| Under 20 | Acceptable | Keep the existing controls |
| 20 to under 70 | Possible | Watch it and plan controls |
| 70 to under 200 | Substantial | Take planned action |
| 200 to under 400 | High | Act soon |
| 400 or more | Very high | Act now; stop the work if needed |

Scales and limits vary slightly between published versions. Agree on one version and use it for the whole site.

## Example 1: forklift and pedestrians

Forklifts and pedestrians share the main aisle and there is no separate walkway. Probability **3**, frequency **6** (several crossings a day), severity **40** (could be fatal):

> Risk = 3 × 6 × 40 = **720 → Very high**

**Controls:** a walkway with a physical barrier, mirrors at blind corners, blue lights on the trucks. Probability drops to **0.5**:

> Risk = 0.5 × 6 × 40 = **120 → Substantial**

It is still substantial because the severity has not changed. The next step is to cut the time both use the aisle.

## Example 2: lifting from a low pallet

A worker lifts 12 kg cartons from a low pallet all shift. [REBA](/en/guides/reba-assessment/) is 10 and the [NIOSH lifting index](/en/guides/niosh-lifting-equation/) 1.84, so probability is **6**, frequency **10** and severity **7**:

> Risk = 6 × 10 × 7 = **420 → Very high**

With a pallet raiser and hourly rotation, probability drops to **1** and frequency to **6**:

> Risk = 1 × 6 × 7 = **42 → Possible**

The probability score here rests on a measured posture, not on a guess.

## What is a 5×5 risk matrix?

A 5×5 matrix uses two scores: **Risk = Probability (1–5) × Severity (1–5)**. The result runs from 1 to 25. How often people are exposed is not scored separately.

| Score | Probability | Severity |
| --- | --- | --- |
| 1 | Very low: almost never | Very minor: first aid, no time lost |
| 2 | Low: once a year | Minor: outpatient treatment, no day lost |
| 3 | Medium: a few times a year | Moderate: minor injury, hospital treatment |
| 4 | High: once a month | Serious: severe injury, occupational disease |
| 5 | Very high: weekly or daily | Very serious: death, permanent disability |

| Score | Class | What to do |
| --- | --- | --- |
| 1–6 | Tolerable | Keep the existing controls |
| 8, 9, 10, 12 | Moderate | Plan and start action to reduce the risk |
| 15, 16, 20 | Substantial | Act urgently, then decide whether work can go on |
| 25 | Intolerable | Do not start the work, or stop it, until the risk is lower |

<figure class="rehber-gorsel">
  <img src="/img/rehber/en/risk-matrix-5x5.svg" width="560" height="440" alt="5×5 risk matrix with probability in rows and severity in columns; the six hazards of the example below are marked with letters" loading="lazy" decoding="async" />
  <figcaption>The letters are the rows of the example below. Four of the six hazards land on the same colour.</figcaption>
</figure>

Class limits differ between sources; some put everything from 15 up in one class. Pick one table for the site and keep to it.

## Risk assessment example: one warehouse, two methods

Six warehouse hazards, each scored with both methods. The scores are illustrative; yours will differ.

| Hazard | Fine-Kinney | 5×5 matrix |
| --- | --- | --- |
| **A.** Forklifts and pedestrians share an aisle | 3 × 6 × 40 = **720** Very high | 3 × 5 = **15** Substantial |
| **B.** Lifting cartons from a low pallet all shift | 6 × 10 × 7 = **420** Very high | 4 × 3 = **12** Moderate |
| **C.** Cartons falling from the top rack level | 3 × 6 × 15 = **270** High | 3 × 4 = **12** Moderate |
| **D.** Hydrogen building up in the battery charging area | 3 × 6 × 40 = **720** Very high | 3 × 5 = **15** Substantial |
| **E.** Cutting a hand while opening cartons | 6 × 6 × 3 = **108** Substantial | 4 × 2 = **8** Moderate |
| **F.** Slipping on a wet ramp | 3 × 6 × 7 = **126** Substantial | 3 × 3 = **9** Moderate |

Controls, and the Fine-Kinney score once they are in place:

| Hazard | Control | After |
| --- | --- | --- |
| **A** | Walkway with a barrier, mirrors at blind corners, blue lights | 0.5 × 6 × 40 = **120** Substantial |
| **B** | Pallet raiser, hourly rotation | 1 × 6 × 7 = **42** Possible |
| **C** | Mesh behind the racks, only wrapped pallets on the top level | 0.5 × 6 × 15 = **45** Possible |
| **D** | Ventilation, gas detector, no ignition sources | 0.5 × 6 × 40 = **120** Substantial |
| **E** | Self-retracting knife, cut-resistant gloves | 1 × 6 × 3 = **18** Acceptable |
| **F** | Canopy, anti-slip surface, mopping when it rains | 1 × 6 × 7 = **42** Possible |

**What does the table show?** Both methods put the forklift and the charging area first. The difference is in the middle: the 5×5 matrix calls the other four rows "Moderate", so it does not say where to start. Fine-Kinney splits the same four rows into three classes and puts B in the top class with the forklift. B reaches 420 because the job repeats all shift and scores 10 for frequency. The 5×5 matrix has no place for that.

**Why are A and D still "Substantial"?** The controls lowered the probability, but the outcome could still be fatal. Do not close these rows; keep checking that the controls work.

## Fine-Kinney or a 5×5 matrix?

| | Fine-Kinney | 5×5 matrix |
| --- | --- | --- |
| Scores | Probability, frequency, severity | Probability, severity |
| Range | 0.1–10,000 | 1–25 |
| Strength | Takes exposure into account, finer classes | Simple, quick, easy to explain |
| Weakness | Choosing the scores needs more judgement | Does not separate frequent from rare exposure |
| Use it when | Many hazards need ranking; repeated jobs | First screening, a small site with few hazards |

**Related methods:** Back the likelihood and severity of physical hazards with measurements rather than guesses: [noise exposure](/en/guides/noise-exposure-calculation/), [WBGT heat stress](/en/guides/wbgt-heat-stress/) and [lighting measurement](/en/guides/workplace-lighting-measurement/). For musculoskeletal risks, [REBA](/en/guides/reba-assessment/) gives a more detailed answer.

## Common mistakes

- **Scoring the fix too kindly.** Lower the score only once the control is in place and you have checked that it works.
- **Expecting severity to fall.** Most controls reduce probability or exposure. Severity falls only when the hazard itself changes, such as a lighter load or a lower speed.
- **One person choosing the scores.** Include the people who do the job.

Sources: Fine, W. T. (1971). Mathematical evaluations for controlling hazards. *Journal of Safety Research*, 3(4), 157–166. Kinney, G. F. and Wiruth, A. D. (1976). *Practical Risk Analysis for Safety Management*. NWC TP 5865.
