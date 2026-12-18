---
layout: ../../../layouts/Guide.astro
title: "REBA assessment: free calculator, worksheet and step-by-step example"
description: "REBA (Rapid Entire Body Assessment) calculator, free Excel and PDF worksheet, full Tables A, B and C, risk levels and a before-and-after warehouse example."
updated: "2026-12-16"
image: "/img/durus/og.jpg"
topic: "REBA scoring"
group: "ergonomics"
alt: "/tr/rehber/reba-nasil-hesaplanir/"
tool:
  name: "Duruş – Ergonomics analysis"
  cta: "Score REBA from a photo or video frame: joint points are found automatically and the angles measured for you. Nothing is uploaded."
  url: "https://durus.ysfdurak.com/en/"
  project: "/en/projects/durus-ergonomi-analizi/"
  shot: "/img/durus/analiz-en.webp"
---

**Short answer:** REBA stands for Rapid Entire Body Assessment. It scores how risky a working posture is for the musculoskeletal system, looking at the whole body. The trunk, neck and legs are scored as Group A; the upper arm, forearm and wrist as Group B. Load, coupling and activity scores are added on top. The final score runs from 1 to 15, and **8 or more means high risk**: the posture should be investigated and changed soon.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/reba/koli-yukleme.webp" width="1200" height="800" alt="Two workers loading cardboard boxes into a van" loading="lazy" decoding="async" />
  <figcaption>Jobs where the whole body works and the posture keeps changing, such as picking and placing cartons, are what REBA was designed for.</figcaption>
</figure>

Below, every step is worked through with one example: a warehouse worker picking a carton from a low pallet.

## REBA calculator

<div class="ka" data-hesap="reba"><p>Loading the calculator… If JavaScript is off, follow the steps below.</p></div>
<script src="/js/hesaplayicilar.js" defer></script>

<p class="form-indir"><strong>Free worksheet:</strong> a printable one-page REBA form with angle drawings, and an Excel version of the same form. Tick the rows that apply; the scores, the table cells and the risk level fill in by themselves. <a class="btn kucuk" href="/dosya/reba-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/reba-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## When to use REBA

- Whole-body jobs with changing postures: lifting, placing, shelf replenishment, assembly.
- To turn "this job looks bad" into a number and set priorities between jobs.
- To check whether an improvement really lowered the risk (before and after).

For seated work dominated by the arms, [RULA](/en/guides/rula-assessment/) usually fits better. For repeated lifting, the [NIOSH lifting equation](/en/guides/niosh-lifting-equation/) looks at the load in more detail.

## The example posture

The worker picks a 12 kg carton from a pallet about 15 cm above the floor:

- Trunk bent forward 45°, neck bent forward 25°.
- Both feet on the floor, knees bent 40°.
- Upper arm raised forward 50°, elbow bent 110°, wrist bent 20°.
- The carton has no handles but can be gripped. The movement is repeated more than four times a minute.

## Step 1. Group A: trunk, neck, legs

<div class="table-wrap" role="region" aria-label="REBA Group A scores" tabindex="0">

| Body part | Position | Score |
| --- | --- | --- |
| Trunk | Upright | 1 |
| | 0–20° forward or backward | 2 |
| | 20–60° forward, or more than 20° backward | 3 |
| | More than 60° forward | 4 |
| | Twisted or side-bent | +1 |
| Neck | 0–20° forward | 1 |
| | More than 20° forward or any extension | 2 |
| | Twisted or side-bent | +1 |
| Legs | Weight on both legs, walking or sitting | 1 |
| | Weight on one leg or unstable | 2 |
| | Knees bent 30–60° | +1 |
| | Knees bent more than 60° (not sitting) | +2 |

</div>

**In the example:** trunk 45° → **3**, neck 25° → **2**, legs on both feet (1) plus knees at 40° (+1) → **2**.

These three scores are looked up in **Table A**: the row is the trunk score, the column is the neck score and, below it, the legs score. Trunk 3, neck 2, legs 2 → **5**.

<div class="table-wrap reba-tablo" role="region" aria-label="REBA Table A" tabindex="0">
<table id="tablo-a">
<thead><tr><th rowspan="2">Trunk ↓ · legs →</th><th colspan="4">Neck 1</th><th colspan="4">Neck 2</th><th colspan="4">Neck 3</th></tr><tr><th>1</th><th>2</th><th>3</th><th>4</th><th>1</th><th>2</th><th>3</th><th>4</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead>
<tbody><tr><th scope="row">1</th><td>1</td><td>2</td><td>3</td><td>4</td><td>1</td><td>2</td><td>3</td><td>4</td><td>3</td><td>3</td><td>5</td><td>6</td></tr><tr><th scope="row">2</th><td>2</td><td>3</td><td>4</td><td>5</td><td>3</td><td>4</td><td>5</td><td>6</td><td>4</td><td>5</td><td>6</td><td>7</td></tr><tr><th scope="row">3</th><td>2</td><td>4</td><td>5</td><td>6</td><td>4</td><td><strong>5</strong></td><td>6</td><td>7</td><td>5</td><td>6</td><td>7</td><td>8</td></tr><tr><th scope="row">4</th><td>3</td><td>5</td><td>6</td><td>7</td><td>5</td><td>6</td><td>7</td><td>8</td><td>6</td><td>7</td><td>8</td><td>9</td></tr><tr><th scope="row">5</th><td>4</td><td>6</td><td>7</td><td>8</td><td>6</td><td>7</td><td>8</td><td>9</td><td>7</td><td>8</td><td>9</td><td>9</td></tr></tbody>
</table>
</div>

### Load score

<div class="table-wrap" role="region" aria-label="REBA load score" tabindex="0">

| Load | Score |
| --- | --- |
| Less than 5 kg (11 lb) | 0 |
| 5–10 kg (11–22 lb) | 1 |
| More than 10 kg (22 lb) | 2 |
| Shock or rapid build-up of force | +1 |

</div>

12 kg → **+2**. **Score A = 5 + 2 = 7**.

## Step 2. Group B: upper arm, forearm, wrist

<div class="table-wrap" role="region" aria-label="REBA Group B scores" tabindex="0">

| Body part | Position | Score |
| --- | --- | --- |
| Upper arm | 20° back to 20° forward | 1 |
| | More than 20° back, or 20–45° forward | 2 |
| | 45–90° forward | 3 |
| | More than 90° forward | 4 |
| | Arm abducted or rotated | +1 |
| | Shoulder raised | +1 |
| | Arm supported or person leaning | −1 |
| Forearm | Elbow bent 60–100° | 1 |
| | Less than 60° or more than 100° | 2 |
| Wrist | 0–15° flexion or extension | 1 |
| | More than 15° | 2 |
| | Deviated or twisted | +1 |

</div>

**In the example:** upper arm 50° → **3**, forearm 110° → **2**, wrist 20° → **2**.

These scores are looked up in **Table B**: the row is the upper arm, the column is the forearm and, below it, the wrist. Upper arm 3, forearm 2, wrist 2 → **5**.

<div class="table-wrap reba-tablo" role="region" aria-label="REBA Table B" tabindex="0">
<table id="tablo-b">
<thead><tr><th rowspan="2">Upper arm ↓ · wrist →</th><th colspan="3">Forearm 1</th><th colspan="3">Forearm 2</th></tr><tr><th>1</th><th>2</th><th>3</th><th>1</th><th>2</th><th>3</th></tr></thead>
<tbody><tr><th scope="row">1</th><td>1</td><td>2</td><td>2</td><td>1</td><td>2</td><td>3</td></tr><tr><th scope="row">2</th><td>1</td><td>2</td><td>3</td><td>2</td><td>3</td><td>4</td></tr><tr><th scope="row">3</th><td>3</td><td>4</td><td>5</td><td>4</td><td><strong>5</strong></td><td>5</td></tr><tr><th scope="row">4</th><td>4</td><td>5</td><td>5</td><td>5</td><td>6</td><td>7</td></tr><tr><th scope="row">5</th><td>6</td><td>7</td><td>8</td><td>7</td><td>8</td><td>8</td></tr><tr><th scope="row">6</th><td>7</td><td>8</td><td>8</td><td>8</td><td>9</td><td>9</td></tr></tbody>
</table>
</div>

### Coupling score

<div class="table-wrap" role="region" aria-label="REBA coupling score" tabindex="0">

| Coupling | Score |
| --- | --- |
| Good: well-fitting handle, power grip | 0 |
| Fair: no handle, but the hand can hold it | 1 |
| Poor: hard to hold, not safe | 2 |
| Unacceptable: no handhold, held with other body parts | 3 |

</div>

A carton without handles → **+1**. **Score B = 5 + 1 = 6**.

## Step 3. Table C and the activity score

Score A (row) and Score B (column) are combined in **Table C**. Score A 7 and Score B 6 → **9**.

<div class="table-wrap reba-tablo" role="region" aria-label="REBA Table C" tabindex="0">
<table id="tablo-c">
<thead><tr><th>Score A ↓ · B →</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr></thead>
<tbody><tr><th scope="row">1</th><td>1</td><td>1</td><td>1</td><td>2</td><td>3</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>7</td><td>7</td></tr><tr><th scope="row">2</th><td>1</td><td>2</td><td>2</td><td>3</td><td>4</td><td>4</td><td>5</td><td>6</td><td>6</td><td>7</td><td>7</td><td>8</td></tr><tr><th scope="row">3</th><td>2</td><td>3</td><td>3</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>7</td><td>8</td><td>8</td><td>8</td></tr><tr><th scope="row">4</th><td>3</td><td>4</td><td>4</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>8</td><td>9</td><td>9</td><td>9</td></tr><tr><th scope="row">5</th><td>4</td><td>4</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>8</td><td>9</td><td>9</td><td>9</td><td>9</td></tr><tr><th scope="row">6</th><td>6</td><td>6</td><td>6</td><td>7</td><td>8</td><td>8</td><td>9</td><td>9</td><td>10</td><td>10</td><td>10</td><td>10</td></tr><tr><th scope="row">7</th><td>7</td><td>7</td><td>7</td><td>8</td><td>9</td><td><strong>9</strong></td><td>9</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td></tr><tr><th scope="row">8</th><td>8</td><td>8</td><td>8</td><td>9</td><td>10</td><td>10</td><td>10</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td></tr><tr><th scope="row">9</th><td>9</td><td>9</td><td>9</td><td>10</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td><td>12</td><td>12</td><td>12</td></tr><tr><th scope="row">10</th><td>10</td><td>10</td><td>10</td><td>11</td><td>11</td><td>11</td><td>11</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td></tr><tr><th scope="row">11</th><td>11</td><td>11</td><td>11</td><td>11</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td></tr><tr><th scope="row">12</th><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td><td>12</td></tr></tbody>
</table>
</div>

Finally, add the activity score, +1 for each of these:

- One or more body parts held still for longer than a minute.
- Small-range movements repeated more than four times a minute.
- Rapid, large changes in posture, or an unstable base.

Here the movement is repeated more than four times a minute → **+1**.

**REBA score = 9 + 1 = 10**

## Step 4. Read the risk level

<div class="table-wrap" role="region" aria-label="REBA risk levels" tabindex="0">

| REBA score | Risk | Action |
| --- | --- | --- |
| 1 | Negligible | None needed |
| 2–3 | Low | Change may be needed |
| 4–7 | Medium | Investigate; change needed |
| 8–10 | High | Investigate and change soon |
| 11–15 | Very high | Change now |

</div>

The example scores 10: **high risk**.

<figure class="rehber-gorsel">
  <a href="/img/rehber/reba/durus-poz-analizi-en.webp" title="Open full size"><img src="/img/rehber/reba/durus-poz-analizi-en.webp" width="1400" height="536" alt="Duruş posture analysis: joint points drawn on a photo of a worker lifting a box, trunk 73°, knee 47°, upper arm 53°; next to it REBA 10, high risk, with the calculation breakdown" loading="lazy" decoding="async" /></a>
  <figcaption>Duruş's sample frame (face blurred): joint points are found automatically and the angles measured on the photo. With a 12 kg load, fair coupling and repetition, this posture also scores REBA 10.</figcaption>
</figure>

<figure class="rehber-gorsel">
  <a href="/img/rehber/reba/durus-reba-puan-en.webp" title="Open full size"><img src="/img/rehber/reba/durus-reba-puan-en.webp" width="1003" height="542" alt="Duruş REBA breakdown: trunk 4, neck 1, legs 2, Table A 5 plus load 2 equals Score A 7; upper arm 3, forearm 2, wrist 1, Table B 4 plus coupling 1 equals Score B 5; Table C 9 plus activity 1 equals REBA 10" loading="lazy" decoding="async" /></a>
  <figcaption>The breakdown shows the same steps as this guide, so every score can be checked by hand.</figcaption>
</figure>

## Step 5. Measure the fix with the same method

The score sheet also shows what drives the risk. In the example, the trunk, the upper arm and the load stand out. The most effective change is to bring the pallet up to waist height with a scissor lift or pallet raiser.

After the change: trunk 10°, neck 10°, knees almost straight, upper arm 30°, elbow 80°, wrist 10°. Load, coupling and repetition stay the same.

<div class="table-wrap" role="region" aria-label="REBA before and after" tabindex="0">

| | Before | After |
| --- | --- | --- |
| Score A (with load) | 7 | 4 |
| Score B (with coupling) | 6 | 2 |
| Table C | 9 | 4 |
| **REBA** | **10 · High** | **5 · Medium** |

</div>

The risk is halved but still medium. The next step could be a lighter carton or a crate with handles.

**Related methods:** Use [RULA](/en/guides/rula-assessment/) when the work is mainly upper-body, [ROSA](/en/guides/rosa-office-ergonomics/) for office work, and the [NIOSH lifting equation](/en/guides/niosh-lifting-equation/) to judge the load itself.

## Common mistakes

- **Guessing angles by eye.** The 20°, 45° and 60° thresholds change the score. Near a threshold, a few degrees can move the result by a whole step.
- **Scoring one moment only.** Score the most demanding posture and the most frequent one separately.
- **Mixing up left and right.** Score Group B for the more loaded side, or score both sides.
- **Treating the score as the decision.** REBA sets priorities. High-scoring jobs need a closer look and the worker's own view.

## Scoring REBA from a photo or video

Measuring angles on the floor with a goniometer is slow. Picking a frame from a video and marking the joints is faster and leaves a record.

[Duruş](https://durus.ysfdurak.com/en/) does this in the browser: it asks for the type of work first and opens the method that fits (REBA for lifting and moving work, RULA for seated or fixed stations, [OWAS](/en/guides/owas-method/) for many postures). It finds the joint points in the image, measures the angles and exports a one-page Excel or PDF form. Without a photo you can pick the angles by eye on the drawings. The image never leaves your device and there is nothing to install. The worked example in this guide was checked against Duruş's REBA tables.

## References

- Hignett, S. and McAtamney, L. (2000). Rapid Entire Body Assessment (REBA). *Applied Ergonomics*, 31(2), 201–205.
