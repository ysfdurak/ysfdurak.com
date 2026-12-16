---
layout: ../../../layouts/Guide.astro
title: "Daily noise exposure (LEX,8h): formula, example and Excel worksheet"
description: "Calculate daily noise exposure LEX,8h from sound levels and times: formula, action values, a warehouse example with controls, and a free Excel and PDF worksheet."
updated: "2026-12-16"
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

<p class="form-indir"><strong>Free worksheet:</strong> an Excel file that calculates LEX,8h, the share of each area and the action level before and after a fix, and a printable measurement sheet. <a class="btn kucuk" href="/dosya/noise-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/noise-worksheet.pdf" download>PDF</a></p>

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

## Worked example: the sorter area

Measured with a calibrated sound level meter:

| Area | LAeq | Time | Share of the daily energy |
| --- | --- | --- | --- |
| Sorter induction | 90 dB(A) | 3 h | 86% |
| Packing | 82 dB(A) | 3 h | 14% |
| Breaks and office | 70 dB(A) | 2 h | 1% |

> LEX,8h = 10 × log₁₀ [ (3/8)·10⁹ + (3/8)·10^8.2 + (2/8)·10⁷ ] ≈ **86.4 dB(A)**

That is above the upper action value and close to the limit. The shares are rounded, so they add up to 101. The three hours at the sorter cause almost all of it, so start there.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/gurultu/durus-gurultu-en.webp" title="Open full size"><img src="/img/rehber/gurultu/durus-gurultu-en.webp" width="1143" height="429" alt="Duruş noise result: 90 dB(A) for 3 h, 82 dB(A) for 3 h and 70 dB(A) for 2 h give LEX,8h 86.4 dB(A), upper action value exceeded" loading="lazy" decoding="async" /></a>
  <figcaption>The same day in Duruş: LEX,8h 86.4 dB(A), upper action value exceeded.</figcaption>
</figure>

## What the controls achieve

| Option | LEX,8h | Result |
| --- | --- | --- |
| Today | 86.4 dB(A) | Above the upper action value |
| Rotation: 1.5 h at the sorter, 4.5 h packing | 84.5 dB(A) | Above the lower action value |
| Enclosing the sorter: 90 → 84 dB(A) | 81.9 dB(A) | Above the lower action value |
| Both | 81.4 dB(A) | Above the lower action value |

Work in this order: reduce noise at the source, stop it spreading, organise the work, and only then rely on hearing protection.

## Common mistakes

- **Averaging decibels.** Equal times at 90 and 70 dB(A) do not average 80; the energy average is close to 87.
- **Using a phone app for a legal assessment.** You need a calibrated instrument.
- **Measuring only the loudest spot.** Exposure covers every area the person works in.
