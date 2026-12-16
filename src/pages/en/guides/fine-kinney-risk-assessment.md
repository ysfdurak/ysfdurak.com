---
layout: ../../../layouts/Guide.astro
title: "Fine-Kinney risk assessment: calculator, scales and Excel template"
description: "Fine-Kinney risk assessment with a free calculator, probability, exposure and severity scales, risk classes, two worked examples and an Excel and PDF template."
updated: "2026-12-16"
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

<p class="form-indir"><strong>Free worksheet:</strong> a 40-row Excel risk table that calculates the score and class before and after controls, and a printable PDF. <a class="btn kucuk" href="/dosya/fine-kinney-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/fine-kinney-worksheet.pdf" download>PDF</a></p>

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

## Fine-Kinney or a 5×5 matrix?

| | Fine-Kinney | 5×5 matrix |
| --- | --- | --- |
| Scores | Probability, frequency, severity | Probability, severity |
| Range | 0.1–10,000 | 1–25 |
| Strength | Takes exposure into account, finer classes | Simple, quick, easy to explain |
| Weakness | Choosing the scores needs more judgement | Does not separate frequent from rare exposure |

## Common mistakes

- **Scoring the fix too kindly.** Lower the score only once the control is in place and you have checked that it works.
- **Expecting severity to fall.** Most controls reduce probability or exposure. Severity falls only when the hazard itself changes, such as a lighter load or a lower speed.
- **One person choosing the scores.** Include the people who do the job.

Sources: Fine, W. T. (1971). Mathematical evaluations for controlling hazards. *Journal of Safety Research*, 3(4), 157–166. Kinney, G. F. and Wiruth, A. D. (1976). *Practical Risk Analysis for Safety Management*. NWC TP 5865.
