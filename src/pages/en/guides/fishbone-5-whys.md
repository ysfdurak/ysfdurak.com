---
layout: ../../../layouts/Guide.astro
title: "Fishbone diagram and 5 Whys: root cause analysis with an example"
description: "Root cause analysis step by step: collect causes on a fishbone (Ishikawa) diagram, check them against evidence and dig deeper with 5 Whys. Online tool and free worksheet."
updated: "2026-12-26"
topic: "Fishbone & 5 Whys"
group: "quality"
alt: "/tr/rehber/5-neden-balik-kilcigi/"
tool:
  name: "İvme – Suggestion and Kaizen Centre"
  cta: "Record the improvement that comes out of the root cause as a suggestion and follow its owner, date and savings."
  url: "https://ivme-en.ysfdurak.com/"
  project: "/en/projects/ivme-oneri-kaizen/"
  shot: "/img/ivme/durum-panosu-en.webp"
---

**Short answer:** Root cause analysis finds the cause that, once removed, stops the problem from coming back. Two tools work together: a **fishbone (Ishikawa) diagram** **collects** possible causes under headings, and **5 Whys** starts from the strongest one and **goes deeper** by asking why. A cause is not a root cause until it is **verified with data**.

## Which one, and when?

| Situation | Tool |
| --- | --- |
| The cause is unclear and many factors are possible | Fishbone first, then rule causes out with data |
| One cause is strong and you need to go deeper | 5 Whys |
| A customer complaint or repeat fault that has to be closed on paper | Both, within an 8D report (step D4) |
| Nothing has gone wrong yet; the process is being designed | FMEA |

## How to fill in a fishbone diagram

The problem goes in the head of the fish and the causes on the bones. In manufacturing the usual branches are the **6Ms**:

| Branch | Ask |
| --- | --- |
| **Man** (people) | Skill, experience, fatigue? |
| **Machine** | Condition and maintenance? |
| **Method** | Way of working, instructions? |
| **Material** | Fabric, parts, packaging? |
| **Measurement** | Is there data, and is it right? |
| **Mother nature** (environment) | Layout, light, temperature? |

Fit the branches to the work. Start from a ready-made set and delete what you do not use:

| Set | Branches | Where? |
| --- | --- | --- |
| **4M** | People, machine, material, method | Small production problems |
| **6M** | 4M + measurement, environment | Production, warehouse, maintenance |
| **4P** | Policies, procedures, people, plant | Services and offices |
| **By process** | The steps of the process | When you do not know where it starts |

Then, in order:

| Step | What to do | Watch out |
| --- | --- | --- |
| 1 | Write the problem in the head | No culprits and no solutions |
| 2 | Ask the people who do the work and write everything down | Collect first, discuss later |
| 3 | Place the causes on the branches | Ask once more about an empty branch |
| 4 | Write the evidence next to each cause | Measured, seen or a guess |
| 5 | Pick the three strongest and check them with data | No solution without data |

You do not have to get everyone in a room. Talking to the operator, the technician and the shift lead one by one at the machine works as well. What matters is that the people who do the work have their say in the diagram.

## Case study: why does work pile up on the line?

A textile workshop sews a dress in 13 steps, and half-finished work piles up between the stations. The study chose branches that suit the workshop: layout, maintenance and management instead of material, measurement and environment.

<figure class="rehber-gorsel">
  <a href="/img/rehber/en/case-fishbone.svg" title="Open full size"><img src="/img/rehber/en/case-fishbone.svg" width="800" height="524" alt="Fishbone diagram for work piling up: fourteen causes on the branches layout, machine, operator, method, maintenance and management" loading="lazy" decoding="async" /></a>
  <figcaption>The problem on the right, the causes on six branches. Tap to enlarge.</figcaption>
</figure>

The diagram collects causes; it does not say which one is right. For each cause ask: **what do we have that shows this?**

| Possible cause | Evidence so far | Next step |
| --- | --- | --- |
| **Layout:** extra transport | Some consecutive stations are far apart; distance not measured | Measure the route of the part |
| **Method:** no standard | Parts are moved in uncounted piles | Set a transfer quantity |
| **Management:** poor planning | Operators move wherever the pile is | Write down who moves, when and where |
| **Operator:** lack of skill | New operators sew incorrectly; no defect record | Record the defects |
| **Machine:** breakdowns | Repair in 3 of 70 observations on one machine (4%) | Not a priority on that machine |

Measuring turned up one cause that is not on the diagram: the steps take between **38 and 389 seconds**, so the slowest is ten times as long as the fastest. That difference alone is large enough to make work pile up.

- **A fishbone shows what the team thinks of.** Measurement shows what it does not. Open the diagram again after the first measurements.
- **"We saw it" and "we measured it" are not the same.** Keep them apart, and you know what to measure first.

The [line balancing guide](/en/guides/yamazumi-line-balancing/#case-study-a-13-step-sewing-line) shows how this line was balanced.

<p class="form-indir"><strong>Free worksheet:</strong> a blank fishbone, an evidence table and a 5 Whys chain. In Excel the diagram fills itself as you list the causes; the sewing line is included as an example. <a class="btn kucuk" href="/dosya/fishbone-worksheet.xlsx" download>Excel</a> <a class="btn kucuk" href="/dosya/fishbone-worksheet.pdf" download>PDF</a> <a class="tum-formlar" href="/en/worksheets/">All worksheets →</a></p>

## How to do 5 Whys

Take the strongest cause and keep asking why. Each answer has to explain the one before it, and you should be able to check it on the spot.

The best-known example is the stopped machine described by Taiichi Ohno, one of the founders of the Toyota Production System:

<figure class="rehber-gorsel" style="max-width:560px;margin-inline:auto">
  <img src="/img/rehber/en/why-chain.svg" width="560" height="454" alt="5 Whys chain for a stopped machine: the fuse blew, the bearing was short of lubrication, the pump was not drawing enough, the pump shaft was worn, metal scrap got in because there was no strainer" loading="lazy" decoding="async" />
  <figcaption>Read the chain backwards with "therefore": no strainer, therefore scrap gets in, therefore the shaft wears. If every link makes sense, the chain is sound. Example: Ohno (1988).</figcaption>
</figure>

Where you stop decides what you do:

| Where did we stop? | Countermeasure | Result |
| --- | --- | --- |
| Why 1 | Replace the fuse | The machine runs and the fuse blows again |
| Why 3 | Replace the pump | It runs for a while, then the new pump wears too |
| Why 5 | Fit a strainer | No scrap gets in and the chain is broken |

**Five is not a rule.** Sometimes three questions are enough, sometimes it takes seven. Even here you could go one further: why was there no strainer? If the answer points to a gap in the maintenance plan or in how machines are bought, the same fault may be waiting in other machines.

**When do you stop?** When the answer is something you can change, and changing it would keep the problem from coming back.

**Try it yourself:** write possible causes for each branch on the worksheet below, one per line, and the fishbone draws itself. Then build the chain from the strongest cause. "Load the example" brings up the stopped machine; the chain is Ohno's, and the other causes on the branches are ours, added as an illustration.

<div class="ka" data-arac="5neden"><p>Loading the worksheet… If JavaScript is off, use the worksheet above.</p></div>
<script src="/js/kalite-araclari.js" defer></script>

## Verify the countermeasure

Afterwards, look at **the same measure** again. For the machine that is the number of stops and the oil pressure; for the sewing line, the number of parts waiting between stations. If the number has not dropped, what you found was not the root cause: go back to the chain.

A countermeasure that never becomes a task is forgotten. Give each one an **owner** and a **date**.

**Related methods:** To put numbers on a suspected cause, measure it: [time study](/en/guides/time-study/) for step times, [work sampling](/en/guides/work-sampling/) for how often waiting or searching happens. Once the root cause is verified, carry the permanent fix and its verification through with [8D](/en/guides/8d-problem-solving/).

## Common mistakes

- **Stopping at "human error".** The next question is always: why did the system allow it?
- **Jumping to another branch at every why.** 5 Whys follows one chain; if it splits, write each branch as its own chain.
- **Declaring a root cause without checking.** A cause from brainstorming is a hypothesis until data supports it.
- **Stopping at something outside your control.** "It was raining" cannot be a root cause; "why does the floor get slippery in the rain?" carries on.
- **Doing the analysis alone.** Without the people who do the work, branches stay empty.

## Frequently asked questions

**Are the branches always the 6Ms?** No. Services and offices often use the 4Ps (policies, procedures, people, plant) or branches of their own. What matters is that the branches cover every area a cause could come from.

**Which is better, fishbone or 5 Whys?** One gives breadth and the other depth. For a complex problem, start with the fishbone and then run 5 Whys on the cause you picked.

## Sources

- Ohno, T. (1988). *Toyota Production System: Beyond Large-Scale Production*, p. 17. Summary of the example: [Lean Enterprise Institute, Five Whys](https://www.lean.org/lexicon-terms/five-whys/).
