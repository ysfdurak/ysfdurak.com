---
layout: ../../../layouts/Guide.astro
title: "WBGT calculator: heat stress limits by workload, formulas and a worked example"
description: "Free WBGT calculator with ISO 7243 reference values by workload and acclimatisation, indoor and outdoor formulas, a loading-dock example and the controls that help."
updated: "2026-12-29"
image: "/img/durus/og.jpg"
topic: "WBGT heat stress"
group: "ergonomics"
alt: "/tr/rehber/isi-stresi-wbgt/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Enter your thermometer readings and the workload; WBGT and the comparison with the reference value are calculated for you. Runs in the browser, no sign-up."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/analiz-en.webp"
---

**Short answer:** Heat stress depends on more than air temperature. Humidity, radiant heat (hot surfaces, sunshine), air movement and how hard people work all matter. **WBGT (Wet Bulb Globe Temperature)** combines the environmental factors into one temperature. You then compare it with a **reference value** that falls as the workload rises and is lower for workers who are not acclimatised to heat. If WBGT is above the reference value, you need controls and, near or above the limit, a more detailed assessment. The method is standardised in ISO 7243.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/isi-stresi/yukleme-rampasi.webp" width="1200" height="800" alt="Row of loading dock doors on a sunlit warehouse wall" loading="lazy" decoding="async" />
  <figcaption>Sun-facing dock doors and hot metal surfaces add radiant heat that a normal thermometer does not show.</figcaption>
</figure>

## WBGT calculator

<div class="ka" data-hesap="wbgt"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> a one-page WBGT form and an Excel version of the same form, with rows for ten readings during the day. <a class="btn kucuk" href="/dosya/wbgt-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/wbgt-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## How WBGT is calculated

Three readings are used:

- **Natural wet-bulb temperature (t<sub>nw</sub>):** a thermometer with a wet wick, exposed to natural air movement. It reflects humidity and air speed.
- **Globe temperature (t<sub>g</sub>):** a thermometer inside a 150 mm black globe. It reflects radiant heat.
- **Dry-bulb (air) temperature (t<sub>a</sub>):** shaded from the sun. It is only needed outdoors in sunshine.

> Indoors, or outdoors without direct sun: **WBGT = 0.7 × t<sub>nw</sub> + 0.3 × t<sub>g</sub>**
>
> Outdoors in direct sun: **WBGT = 0.7 × t<sub>nw</sub> + 0.2 × t<sub>g</sub> + 0.1 × t<sub>a</sub>**

The wet-bulb reading carries 70% of the weight for a reason: in humid air sweat cannot evaporate, so the body loses its main way of cooling down.

## Reference values

The reference value falls as the metabolic rate rises, and it is lower again for people who are not acclimatised (new starters, people back from holiday or sick leave). ISO 7243 gives this value both as an equation and as a table, and the two differ by up to 1.6 °C. The table below shows the lower, more cautious of the two for each workload.

<div class="table-wrap" role="region" aria-label="WBGT reference values by workload" tabindex="0">

| Workload | Example | Acclimatised | Not acclimatised |
| --- | --- | --- | --- |
| Resting | Sitting | 33.0 °C | 30.8 °C |
| Light | Seated hand work, slow walking | 30.0 °C | 28.1 °C |
| Moderate | Sustained arm and leg work, pushing a hand truck | 28.0 °C | 25.0 °C |
| Heavy | Intense arm and trunk work, carrying heavy cartons | 26.0 °C | 23.0 °C |
| Very heavy | Climbing stairs, working near maximum pace | 25.0 °C | 20.0 °C |

</div>

These values assume ordinary work clothing. For other clothing, add the ISO 7243 clothing adjustment to the measured WBGT and compare the total with the reference: +3 °C for double-layer woven clothing, +2 °C for non-woven polyolefin coveralls, +11 °C for vapour-barrier coveralls with a hood.

In the United States, OSHA and NIOSH use the same WBGT measurement with their own limit tables (the NIOSH recommended alert and exposure limits and the ACGIH threshold limit values). The logic is the same: higher workload, lower limit; not acclimatised, lower again.

## Worked example: a loading dock in summer

A July afternoon, manual loading on an enclosed dock. The dock doors face the sun and the metal surfaces are hot.

- Natural wet-bulb temperature: 26 °C
- Globe temperature: 38 °C
- Workload: heavy (carrying cartons); the team is acclimatised

> WBGT = 0.7 × 26 + 0.3 × 38 = **29.6 °C**
>
> Reference (heavy work, acclimatised) = **26.0 °C** → **3.6 °C over**

The reference value is clearly exceeded. For a new starter who is not acclimatised, the reference is 23.0 °C, so the margin grows to 6.6 °C.

<figure class="rehber-gorsel dar">
  <a href="/img/rehber/isi-stresi/durus-wbgt-en.webp" title="Open full size"><img src="/img/rehber/isi-stresi/durus-wbgt-en.webp" width="1143" height="534" alt="Duruş heat stress result: WBGT 29.6 °C, reference for heavy work 26.0, difference plus 3.6 °C, high risk" loading="lazy" decoding="async" /></a>
  <figcaption>The same example in Duruş: WBGT 29.6 °C against a reference of 26.0 °C for heavy, acclimatised work. The app suggests controls below the result.</figcaption>
</figure>

**Controls:**

- A radiant screen on the dock doors and large fans lower the globe temperature from 38 to 32 °C.
- A pallet truck and a roller conveyor for loading lower the workload from "heavy" to "moderate".

> New WBGT = 0.7 × 26 + 0.3 × 32 = **27.8 °C**
>
> New reference (moderate work, acclimatised) = **28.0 °C** → 0.2 °C below the reference

The result is now just under the limit, which is not a comfortable margin. Drinking water, a shaded rest area and monitoring are still needed, and a work–rest schedule should be planned for the hottest hours.

## Types of control

1. **Environment:** ventilation, fans (air speed), shielding radiant sources, shade, spot cooling.
2. **Workload:** mechanical aids, a slower pace. Moving the job down one workload class raises the reference value by roughly 1 to 3 °C (see the table above).
3. **Organisation:** work–rest cycles, a cool rest area, moving heavy jobs to cooler hours.
4. **The person:** water and electrolytes, light and breathable clothing, and a gradual acclimatisation plan of one to two weeks for new starters and people returning from leave.

**Related methods:** Measure [lighting](/en/guides/workplace-lighting-measurement/) on the same walk round, and take the results into a [Fine-Kinney](/en/guides/fine-kinney-risk-assessment/) risk assessment.

## Common mistakes

- **Looking only at the air temperature.** 30 °C in dry, windy air is far less risky than 30 °C in humid air next to a hot wall.
- **Ignoring acclimatisation.** New starters and people back from leave are the highest-risk group, which is why their reference values are lower.
- **Treating a result just under the limit as safe.** WBGT is a screening method. Results near or above the reference value call for a detailed assessment (ISO 7933, predicted heat strain).
- **Measuring at the wrong time or place.** Measure where people actually work, at the hottest time of the shift.

## Doing the calculation in an app

[Duruş](https://durus.ysfdurak.com/en/) calculates WBGT for indoor and outdoor conditions, compares it with the reference value for the workload and acclimatisation status, and suggests controls. [Noise exposure](/en/guides/noise-exposure-calculation/), [vibration](/en/guides/vibration-exposure-calculation/) and lighting calculators are in the same place. The example in this guide was calculated with Duruş using the same formulas and reference values.

## References

- ISO 7243:2017. *Ergonomics of the thermal environment: assessment of heat stress using the WBGT index*.
