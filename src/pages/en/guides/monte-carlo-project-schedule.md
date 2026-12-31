---
layout: ../../../layouts/Guide.astro
title: "Monte Carlo schedule risk analysis: how it differs from PERT, with a worked example"
description: "Give a project finish date as a probability instead of a single date: three-point estimates, PERT, Monte Carlo simulation, P50 and P85 dates, a worked example and published results from an ERP project."
updated: "2026-12-26"
image: "/img/termin-olasiligi/og-en.jpg"
topic: "Schedule risk"
group: "project"
alt: "/tr/rehber/monte-carlo-proje-suresi-tahmini/"
tool:
  name: "Termin Olasılığı – schedule risk"
  cta: "Enter the tasks and three estimates; the P50, P85 and P95 finish dates, the chance of meeting the committed date and the tasks that move it most are worked out for you."
  url: "https://termin.ysfdurak.com/?lang=en"
  project: "/en/projects/termin-olasiligi/"
  shot: "/img/termin-olasiligi/sonuc-en.webp"
---

**Short answer:** Instead of one number per task, take three estimates: **optimistic, most likely and pessimistic**. A Monte Carlo simulation draws a random duration from each range thousands of times and works out the project finish each time, following the task order. The result is not one date but a probability curve: "**50% chance** of finishing in 24 working days, **85% chance** in 26." A plan built from most-likely durations usually gives a date with a low chance of being met.

## Why a single date fails

Plans are usually built from each task's most likely duration. That is optimistic for three reasons:

1. **Durations are not symmetric.** A task can finish a little early but much later than planned: suppliers slip, testing finds defects, approvals wait.
2. **Parallel tasks wait for each other.** When two tasks run side by side and feed the next one, the next task waits for **the later** of the two. Even if each is likely to finish on time, the chance that one of them is late is higher.
3. **The critical path moves.** In some simulation runs the planned critical path stops being critical and another path takes over.

## Three-point estimates and PERT

For each task you ask for three numbers:

- **a: optimistic**, if everything goes well;
- **m: most likely**, what usually happens;
- **b: pessimistic**, if known problems occur (not a disaster scenario).

Classic PERT works out each task's mean and spread as:

> Mean = (a + 4m + b) ÷ 6  Standard deviation = (b − a) ÷ 6

It then adds the means along **one critical path**, combines the variances and assumes a normal distribution. It is quick and can be done by hand. Its weakness is that it ignores the effect of parallel paths from point 2.

## Monte Carlo step by step

1. List the tasks, their predecessors and the three estimates.
2. For each task, draw a random duration from the distribution the estimates define (usually PERT or triangular).
3. Work out the network with those durations: each task waits for the latest of its predecessors. Record the project finish.
4. Repeat steps 2 and 3 thousands of times (10,000 runs is common).
5. Sort the finishes: the middle value is the P50 date and the value at 85% is the P85 date. The chance of finishing by a date is the share of runs that finish by then.

## Worked example: a five-task project

The tasks and estimates are fictional; they are the "Method example" in Termin Olasılığı. Durations are in working days.

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Task | Predecessor | Optimistic | Most likely | Pessimistic | PERT mean |
| --- | --- | --- | --- | --- | --- |
| A. Requirements analysis | – | 2 | 3 | 6 | 3.33 |
| B. Design | A | 3 | 5 | 10 | 5.50 |
| C. Data preparation | A | 4 | 6 | 8 | 6.00 |
| D. Development | B and C | 8 | 10 | 16 | 10.67 |
| E. Testing and go-live | D | 2 | 3 | 7 | 3.50 |

</div>

B and C run in parallel after A; D waits for both.

**Plan with most-likely durations:** 3 + max(5, 6) + 10 + 3 = **22 working days**.

**Classic PERT:** the critical path is A–C–D–E (C's mean is longer than B's). Mean 3.33 + 6 + 10.67 + 3.5 = **23.5 days**, standard deviation 1.83 days; P85 = 23.5 + 1.04 × 1.83 ≈ **25.4 days**.

**Monte Carlo (10,000 runs, PERT distribution):**

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Result | Value |
| --- | --- |
| Chance of meeting the 22-day plan | **18%** |
| P50 | 23.8 days |
| P85 | **26.0 days** |
| P95 | 27.3 days |
| Shortest / longest run | 17.5 / 32.0 days |

</div>

Three lessons:

- **The most-likely plan is met less than one time in five.** Promise 22 days and the project is late eight times out of ten.
- **Classic PERT gives a P85 half a day too early.** The reason is the parallel pair B and C: B finishes after C in **35%** of runs and becomes critical. PERT only sees A–C–D–E and misses those runs.
- **D moves the finish date most.** Its duration has the strongest link with the project finish (correlation 0.72). D is the first task to look at: split its scope, or ask what drives its pessimistic estimate.

## A real project: an ERP implementation

A published study estimated the duration of an ERP implementation project with the same method ([Yıldırım et al., 2026](https://dergipark.org.tr/en/pub/ybs/article/1758708)). Three-point estimates for each activity came from expert judgement, and the simulation ran 10,000 times under three distribution assumptions:

<div class="table-wrap" role="region" aria-label="Table" tabindex="0">

| Method | Mean duration | P90 |
| --- | --- | --- |
| Classic PERT | about 605 days | – |
| Monte Carlo, normal | 609 days | 639 days |
| Monte Carlo, triangular | 614 days | 629 days |
| Monte Carlo, uniform | 624 days | 645 days |

</div>

Two things stand out. Every simulation gives a longer mean than classic PERT. And the distribution assumption changes the answer: 15 days between the means and 16 days between the P90 values, so state which distribution you used. The paper does not publish its activity-level estimates, so these results cannot be recalculated step by step; the table summarises the paper's reported results. The paper itself gives the PERT duration as anywhere from 605 to 607 days in different places.

## Which date should you commit to?

- **P50** is for internal planning: the team aims for it, knowing it may be missed half the time.
- **P85** is for promises to customers, management or other teams.
- **P95** is for when lateness is expensive (a contract, a season opening).

The bigger the gap, the more uncertain the project. The gap between P50 and P85 is the buffer the project needs; holding it once at the end of the project works better than padding every task.

**Related methods:** If the uncertain durations are repeated steps rather than one-off tasks, measure them with a [time study](/en/guides/time-study/) instead of estimating. When a schedule keeps slipping, look for the cause with a [fishbone and 5 Whys](/en/guides/fishbone-5-whys/); when the delay comes from a recurring defect, close it with an [8D](/en/guides/8d-problem-solving/).

## Common mistakes

- **Making the pessimistic estimate a disaster.** It should reflect known, plausible problems, not "the building burns down", or every date stretches meaninglessly.
- **Deriving all three estimates from one number.** Symmetric ranges such as "most likely ±20%" remove the long tail that causes most delays.
- **Collapsing parallel work into one path.** Most delay builds up where parallel branches wait for each other.
- **Treating linked risks as independent.** If one supplier can delay two tasks, they slip together; model that as a separate risk.
- **Running the simulation once and forgetting it.** As finished tasks get real durations the forecast narrows; update it weekly.

## Doing it in the app

[Termin Olasılığı](https://termin.ysfdurak.com/?lang=en) lets you enter the tasks, predecessors and three estimates; a 10,000-run simulation shows the P50, P85 and P95 dates, the chance of meeting the committed date and the tasks that move it most. It puts the classic PERT result alongside and explains the difference. The example in this guide is the app's "Method example" project, and the numbers come from the same calculation.
