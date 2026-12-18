---
layout: ../../../layouts/Guide.astro
title: "Daily noise exposure (LEX,8h): formula, example and Excel worksheet"
description: "Calculate daily noise exposure LEX,8h from sound levels and times: formula, action values, a worked example with real NIOSH measurements, and a free Excel and PDF worksheet."
updated: "2026-12-18"
image: "/img/durus/og.jpg"
topic: "Noise exposure"
group: "ergonomics"
alt: "/tr/rehber/gurultu-maruziyeti-hesaplama/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Enter the sound levels and times of the day; LEX,8h, the action values and the largest contribution are worked out for you."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh-en.webp"
---

**Short answer:** People spend their day in areas with different noise levels. **LEX,8h, the daily personal noise exposure**, turns those levels and times into one number: the steady level that would give the same sound energy over 8 hours. In the EU it is compared with a **lower action value of 80 dB(A), an upper action value of 85 dB(A) and a limit value of 87 dB(A)**.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/gurultu/kulak-koruyucu.webp" width="1200" height="800" alt="A worker wearing safety glasses and ear defenders" loading="lazy" decoding="async" />
  <figcaption>Hearing protection is the last resort; reducing noise at the source comes first.</figcaption>
</figure>

> LEX,8h = 10 × log₁₀ [ Σ (Tᵢ ÷ 8) × 10^(Lᵢ ÷ 10) ]

Lᵢ is the equivalent sound level measured in each area (LAeq, dB(A)) and Tᵢ the time spent there in hours.

<p class="form-indir"><strong>Free worksheet:</strong> a one-page noise form, and an Excel version that calculates LEX,8h, the share of each area and the action level. <a class="btn kucuk" href="/dosya/noise-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/noise-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## Why decibels do not add up

The decibel scale is logarithmic. **Every 3 dB doubles the sound energy.** So:

- 8 hours at 85 dB(A) ≈ 4 hours at 88 dB(A) ≈ 2 hours at 91 dB(A). All three give the same daily exposure.
- Halving the time in a noisy area cuts its contribution by 3 dB.
- Most of the exposure usually comes from a short time at the highest level.

## EU action and limit values

<div class="table-wrap" role="region" aria-label="EU noise values" tabindex="0">

| Value | LEX,8h | Peak (LpC,peak) | What is required? |
| --- | --- | --- | --- |
| Lower action value | 80 dB(A) | 135 dB(C) | Make hearing protection available; inform and train |
| Upper action value | 85 dB(A) | 137 dB(C) | Noise-control programme; hearing protection must be worn; mark the areas |
| Exposure limit value | 87 dB(A) | 140 dB(C) | Not to be exceeded, counting the effect of hearing protection; act immediately |

</div>

These values come from Directive 2003/10/EC. **Other countries differ.** In the United States, OSHA sets 90 dB(A) over 8 hours with a 5 dB exchange rate and an action level of 85 dB(A). The formula above uses a 3 dB exchange rate, so do not use it for OSHA compliance. Check the rules that apply to you.

## Real measurements: a bottling line

The sound levels in this example are real. In November 2022 NIOSH, the US National Institute for Occupational Safety and Health, measured noise in the packaging area of a pharmaceutical plant and published the results in a public report ([HHE 2021-0111-3391, 2023](https://www.cdc.gov/niosh/hhe/reports/pdfs/2021-0111-3391.pdf)). They used a calibrated Type 1 sound level meter (Larson Davis 831) and personal dosimeters.

Some of the levels measured in the bottling room:

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Point | LAeq |
| --- | --- |
| Bottle placing station | 83.9 dB(A) |
| Next to the vibratory bowl that orients the caps | 88.0 dB(A) |
| Drying a part with compressed air | 99.7 dB(A) |
| Background, only the conveyor running | 72.2 dB(A) |

</div>

Full-shift dosimeter results for two operators in the same room: **82.1 and 82.8 dB(A)**. NIOSH works these out like this guide does, with a 3 dB exchange rate over 8 hours. Under the EU values both are **above the lower action value and below the upper one**.

## Worked example: what do 15 minutes of compressed air do?

The report does not break the operator's day down point by point. **The times below are our assumption**; the sound levels are the real measurements above.

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Point | LAeq | Time | Share of the daily energy |
| --- | --- | --- | --- |
| Bottle placing station | 83.9 dB(A) | 6 h | 36% |
| Next to the vibratory bowl | 88.0 dB(A) | 30 min | 8% |
| Drying with compressed air | 99.7 dB(A) | 15 min | 56% |
| Breaks, conveyor only | 72.2 dB(A) | 1 h 15 min | 0.5% |

</div>

> LEX,8h = 10 × log₁₀ [ (6/8)·10^8.39 + (0.5/8)·10^8.8 + (0.25/8)·10^9.97 + (1.25/8)·10^7.22 ] ≈ **87.1 dB(A)**

That is **above the exposure limit value of 87 dB(A)**. Fifteen minutes of the day give more than half of the daily sound energy. Even five minutes of compressed air on its own add up to about 80 dB(A), the lower action value.

Without the compressed air the same day comes to **83.6 dB(A)**, in the same range as the 82.1–82.8 dB(A) the dosimeters measured. The calculation is close to reality, but it does not replace a measurement: only a dosimeter measures the real day.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/gurultu/durus-gurultu-en.webp" title="Open full size"><img src="/img/rehber/gurultu/durus-gurultu-en.webp" width="1143" height="543" alt="Duruş noise result: 83.9 dB(A) for 6 h, 88.0 dB(A) for 0.5 h, 99.7 dB(A) for 0.25 h and 72.2 dB(A) for 1.25 h give LEX,8h 87.1 dB(A), exposure limit exceeded" loading="lazy" decoding="async" /></a>
  <figcaption>The same day in Duruş: LEX,8h 87.1 dB(A). The breakdown shows the largest share comes from the 15 minutes of compressed air.</figcaption>
</figure>

## What the controls achieve

All before and after values come from measurements in the same NIOSH report; only the first row is calculated with the assumed day above.

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Control | Before | After |
| --- | --- | --- |
| Another drying method instead of compressed air (calculated) | LEX,8h 87.1 dB(A) | LEX,8h 83.6 dB(A) |
| A box over the machine's air exhaust (measured) | 67.3 dB(A) | 63.6 dB(A) |
| Standing back while venting a nitrogen tank (measured) | 112.3 dB(A) next to the tank | 85.8 dB(A) at 9 m, 79.2 dB(A) at 37 m |

</div>

NIOSH's first recommendation for this plant points the same way: remove the compressed air or, if that is not possible, use low-noise air nozzles. Hearing protection stays in place for the noisy jobs, on top of the other controls.

Work in this order: reduce noise at the source, stop it spreading, organise the work, and only then rely on hearing protection.

**Related methods:** Measure [lighting](/en/guides/workplace-lighting-measurement/) and [heat stress (WBGT)](/en/guides/wbgt-heat-stress/) on the same walk round; the LEX,8h you find sets severity and likelihood in a [Fine-Kinney](/en/guides/fine-kinney-risk-assessment/) risk assessment.

## Common mistakes

- **Averaging decibels.** Equal times at 90 and 70 dB(A) do not average 80; the energy average is close to 87.
- **Using a phone app for a legal assessment.** You need a calibrated instrument.
- **Measuring only the loudest spot.** Exposure covers every area the person works in.
