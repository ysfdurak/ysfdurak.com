---
layout: ../../../layouts/Guide.astro
title: "How to measure workplace lighting: lux levels table, calculator and Excel worksheet"
description: "Measure workplace lighting with a lux meter step by step: EN 12464-1 lux levels, uniformity (U₀), a sewing workshop example, common measurement mistakes and controls."
updated: "2026-12-18"
image: "/img/durus/og.jpg"
topic: "Workplace lighting"
group: "ergonomics"
alt: "/tr/rehber/aydinlatma-olcumu-nasil-yapilir/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Pick the area and enter the average and lowest readings; the comparison with the reference and suggested controls are worked out for you."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/formlar-niosh-en.webp"
---

**Short answer:** Measure the illuminance with a lux meter at several points on the plane where the work is done. Compare the **average (Ē)** with the reference value for the task, and the **lowest reading divided by the average (uniformity, U₀)** with the reference uniformity. The references come from **EN 12464-1**: for example 100 lx for a stockroom, 300 lx for packing and dispatch, 500 lx for office writing and computer work, and 750 lx for fine work such as sewing.

## Lighting calculator

<div class="ka" data-hesap="isik"><p>Loading the calculator… If JavaScript is off, the steps below will guide you.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> a one-page lighting measurement form (area and reference, measurement conditions, 12 reading points, result and controls) and the same form as an Excel file that works out the average, the lowest reading, U₀ and the result. The sewing workshop example is filled in. <a class="btn kucuk" href="/dosya/lighting-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/lighting-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## Lux levels table

**Ē** is the maintained illuminance: the lowest average that must still be reached on the task area when the lamps have aged and the luminaires are dirty. **U₀** is uniformity: the lowest reading must be at least this fraction of the average.

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Area / task | Ē (lx) | U₀ |
| --- | --- | --- |
| Corridor, passageway | 100 | 0.40 |
| Store room, stock room (not continuously occupied) | 100 | 0.40 |
| Rack storage: aisle between racks, floor level | 150 | 0.50 |
| Open goods storage, no racks | 200 | 0.40 |
| Warehouse: picking, packing, dispatch | 300 | 0.50 |
| Loading ramp, loading and unloading | 200 | 0.40 |
| Rough assembly | 200 | 0.60 |
| Medium-precision assembly, machine work | 300 | 0.60 |
| Office: writing, reading, computer | 500 | 0.60 |
| Fine assembly, sewing, quality control | 750 | 0.70 |
| Very fine assembly, colour inspection | 1000 | 0.70 |

</div>

The warehouse rows follow the 2021 edition. The previous edition gave 150 lx for loading ramps and a uniformity of 0.60 for packing, so check which edition an older report used before comparing.

If a stockroom has a continuously occupied workstation (a stock-count desk, say), 100 lx is not enough; the standard asks for more. EN 12464-1 also limits glare (UGR) and sets colour rendering (Ra). A lux meter does not measure these; they are checked when choosing luminaires.

## How to measure

1. **Define the area and the task.** Pick the reference row. If one area holds different tasks (sewing machines and a buffer rack), assess each separately.
2. **Choose the measuring plane.** Measure at the height where the work is done: the machine bed for sewing, the desk top in an office, the floor in a corridor.
3. **Spread the points.** Lay an evenly spaced grid over the task area and always include the task point itself (the needle area) and its immediate surroundings. Four to nine points for a small workstation, or one per machine in a workshop, is usually enough.
4. **Measure the worst case.** Daylight raises the reading. Measure in the evening or with the blinds closed; if you measured in daylight, say so in the result.
5. **Hold the sensor correctly.** Keep the sensor parallel to the measuring plane and do not shade it with your body or hand; a meter with a separate sensor on a cable helps.
6. **Calculate.** Find the average (Ē) and the lowest reading; U₀ = lowest ÷ average. Compare both with the reference.

> Ē = sum of readings ÷ number of points
>
> U₀ = lowest reading ÷ Ē

**Is a phone app good enough?** A phone's light sensor is built to set screen brightness, and readings can be far off depending on the model. It helps you find the dark spots, but use a calibrated lux meter for decisions and reports. If you measured with a phone, say so clearly in the result.

## Example: sewing workshop

An evening shift in a sewing workshop, no daylight. Ceiling luminaires are evenly spaced and some machines also have a machine light. Suppose these readings are taken at the needle area of eight machines, at machine-bed height:

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Machine | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before (lx) | 820 | 760 | 690 | 540 | 610 | 720 | 480 | 660 |
| After (lx) | 860 | 820 | 780 | 740 | 800 | 840 | 590 | 890 |

</div>

Sewing falls under "Fine assembly, sewing, quality control": **Ē = 750 lx, U₀ = 0.70**.

> Ē = 5280 ÷ 8 = **660 lx** → **88%** of the reference
>
> U₀ = 480 ÷ 660 = **0.73** → above 0.70

The average is a little under the reference and uniformity is adequate, so the result is **slightly low**. The low readings are at machines 4 and 7: one lamp has failed in each of the ceiling luminaires above them, and the luminaires are dusty.

**Controls:**
- Clean the ceiling luminaires and replace the failed lamps.
- Fit machine lights on machines 4 and 7, which have none.

> New Ē = 6320 ÷ 8 = **790 lx** → **105%** of the reference
>
> New U₀ = 590 ÷ 790 = **0.75**

The result is **adequate**. This example is a scenario; the "Load the example from this guide" button in the calculator fills in the same values.

## Result levels

The calculator, the Excel worksheet and Duruş use the same thresholds:

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Average / reference | Result | First control |
| --- | --- | --- |
| 100% or more | Adequate | Keep it, if uniformity is also met |
| 80–99% | Slightly low | Clean luminaires, replace failed lamps |
| 50–79% | Low | Add luminaires, add task lighting |
| Under 50% | Very low | Redesign the lighting |

</div>

Even with an adequate average, a **uniformity below the reference** makes the result at least "slightly low": the eye has to keep adapting between bright and dark spots.

**Related methods:** Measure [noise exposure](/en/guides/noise-exposure-calculation/) and [heat stress (WBGT)](/en/guides/wbgt-heat-stress/) on the same walk round; the results support the likelihood and severity scores of a [Fine-Kinney](/en/guides/fine-kinney-risk-assessment/) risk assessment.

## Common mistakes

- **Measuring in daylight and calling it adequate.** There is no daylight on a winter evening. Measure the worst case.
- **Looking only at the average.** In an area with an adequate average, a desk in the shadow of a rack can still be far too dark. Always work out the lowest reading and U₀.
- **Measuring at the wrong height.** A reading on the floor differs from one on the desk top. Measure on the working plane.
- **Measuring in your own shadow.** Leaning over the sensor lowers the reading.
- **Relaxing because the lamps are new.** Lamps fade and luminaires get dirty. A new installation just above the reference can drop below it within a year, so repeat the measurement regularly.

## Doing it in the app

[Duruş](https://durus.ysfdurak.com/en/) compares the average and lowest readings with the reference for the area, works out uniformity and suggests controls. Heat stress (WBGT), noise and [vibration](/en/guides/vibration-exposure-calculation/) are in the same place. The table, the calculator, the Excel worksheet and Duruş all use the same list; for sewing pick "Fine assembly, sewing, quality control".

Related guides: [WBGT heat stress](/en/guides/wbgt-heat-stress/) · [Noise exposure](/en/guides/noise-exposure-calculation/)

## Sources

- EN 12464-1:2021. *Light and lighting: Lighting of work places, Part 1: Indoor work places*.
