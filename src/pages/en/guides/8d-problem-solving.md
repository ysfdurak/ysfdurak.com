---
layout: ../../../layouts/Guide.astro
title: "8D problem solving: the D0–D8 steps, a worked example and a free worksheet"
description: "8D step by step, from D0 to D8: containment versus permanent fix, root cause, verification, a damaged-parcel example and a worksheet you fill in on the page."
updated: "2026-12-26"
topic: "8D: D0–D8"
group: "quality"
alt: "/tr/rehber/8d-nedir/"
tool:
  name: "İvme – Suggestion and Kaizen Centre"
  cta: "Record the permanent fix that comes out of the 8D as a suggestion and follow its owner, date and savings."
  url: "https://ivme-en.ysfdurak.com/"
  project: "/en/projects/ivme-oneri-kaizen/"
  shot: "/img/ivme/durum-panosu-en.webp"
---

**Short answer:** 8D (**Eight Disciplines**) is a way of solving a recurring or customer-facing problem as a team, in a fixed order and on evidence. First an **interim containment action** protects the customer, then the **root cause** is found with data, a **permanent fix** is put in and its effect verified, and the standard is updated so the same problem does not appear elsewhere. The method was developed at Ford; a preparation step, D0, was added later, which is why the steps are counted D0 to D8.

<figure class="rehber-gorsel rehber-foto">
  <img src="/img/rehber/8d/ekip-toplantisi.webp" width="1200" height="800" alt="A team around a table looking at charts and laptops" loading="lazy" decoding="async" />
  <figcaption>8D is a team job, not one person's: whoever lives with the problem, whoever holds the data and whoever can decide sit at the same table.</figcaption>
</figure>

## The example problem

In an e-commerce warehouse, **damaged-parcel complaints** rose from 3 a week to 11 over the last two months. Most of them are for glass and ceramic products. The steps below are worked through on this example.

## D0 – Prepare and contain the emergency

Does the problem need an 8D? For a one-off error with an obvious cause, 8D is unnecessary weight. It is used for problems that **recur, reach the customer or have no known cause**. If there is an immediate danger, the first action is taken here.

**In the example:** The complaint count and the product group are known, the cause is not: an 8D is opened.

## D1 – Team

Four to six people who have the knowledge and the authority to solve the problem. Someone who does the job must be on the team, together with an owner who can free up time and resources (usually a manager).

**In the example:** The packing shift supervisor, two packers, one person from customer service and the carrier's site contact; the owner is the warehouse manager.

## D2 – Problem description

Write the problem so that it can be measured and has edges: **what, where, when, how much**. Blame and proposed solutions do not belong in the description. The question "where is it not?" is just as useful: in which products, shifts or carriers is the problem **not** seen?

**In the example:** "Since 1 October, damaged-delivery complaints for glass and ceramic products average 11 a week (previous average 3). 80% of the complaints are for orders packed on shift B; there is no rise in textiles or books."

## D3 – Interim containment

Containment protects the customer until the root cause is found. It should be quick and reversible. It may be expensive, because it is not meant to stay.

**In the example:** Glass and ceramic orders are packed at a separate bench, in a double box with extra filling, and get a shake check before dispatch. The following week complaints fall to 4: containment works, but the problem is not solved.

## D4 – Root cause

Two questions find the root cause: **why did the problem occur?** and **why was it not detected?** Skip the second and the weak control stays in place. The tools are [5 Whys and the fishbone diagram](/en/guides/fishbone-5-whys/); a cause does not count as the root cause until it has been **verified with data**.

**In the example:**
- Occurrence: at the start of October shift B switched to a new box supplier, and the new box has thinner fluting. A drop test with the same product in both box types breaks 6 of 10 in the new box and 1 of 10 in the old one.
- Escape: the packing instruction does not name a box type, and packaging material is not checked at goods-in.

## D5 – Choose the permanent fix

A fix is chosen for each root cause and shown to work on a small scale **before** it is rolled out. Check as well that it does not create a new problem (cost, time, safety).

**In the example:** Fragile products go back to the old box specification; the packing instruction now states the box type by product group; a specification check for packaging material is added at goods-in.

## D6 – Implement and verify

The fix is put in and its effect is measured **on the same measure as in D2**. Containment is removed once the effect shows, not before.

**In the example:** Over four weeks damaged-parcel complaints average 2 a week. Double boxing is removed and the count is watched for one more week; it does not rise.

## D7 – Prevent recurrence

The system changes so that the same problem does not appear in other processes or sites: work instructions, supplier specifications, training content, the FMEA.

**In the example:** The box specification is checked at the other two warehouses; a change of packaging material now needs quality approval; an "unsuitable box" row is added to the packing FMEA.

## D8 – Close and recognise the team

The result is shared with the team and the owner, the work is made visible and the report is filed. Recognition makes people more willing to join the next 8D.

## 8D worksheet: fill it in for your own problem

The worksheet below asks for the steps in order and flags the common mistakes as you type: no containment, "why was it not detected?" left unanswered, a root cause that stops at "human error", or no measurement in D6. "Fill in the example" loads the damaged-parcel example from this guide. When you are done, download it for Excel or print it.

<div class="ka" data-arac="8d"><p>Loading the worksheet… If JavaScript is off, write the steps above on paper in the same order.</p></div>
<script src="/js/kalite-araclari.js" defer></script>

## How 8D relates to CAPA

Many quality systems record the same work as a **CAPA** (corrective and preventive action). A CAPA form usually covers what 8D calls D3 to D7. Its common weakness is that the action is closed by ticking "done". That is why **verification in D6** matters: the action does not close until its effect has been measured.

**Related methods:** In D4, find the root cause with a [fishbone diagram and 5 Whys](/en/guides/fishbone-5-whys/). When you promise a date for the permanent fix, work it out [as a probability with Monte Carlo](/en/guides/monte-carlo-project-schedule/) rather than as a single date.

## Common mistakes

- **Writing a solution into the problem description.** "The packers are careless" is an assumption, not a description.
- **Treating containment as the fix.** If double boxing stays because it worked, the cost stays too, and so does the root cause.
- **Stopping at "human error".** Human error is where the questions start. An 8D is not finished until someone has asked why the system allowed that error.
- **Skipping "why was it not detected?"** If the weak control stays, the next defect reaches the customer as well.
- **Closing D6 without measuring.** Verification uses the same measure as D2.

## Frequently asked questions

**How long does an 8D take?** It depends on how complex the problem is. Containment (D3) is usually expected within 24 to 48 hours; the permanent fix and its verification can take weeks.

**What is the difference between 8D and A3?** Both are structured problem solving. A3 is a one-page thinking and communication tool that is also used for improvement projects. 8D is aimed at customer complaints and recurring defects, and asks separately for containment and for verification.

**Is 8D a root cause analysis method?** Root cause analysis is one step of it, D4. 8D also covers what happens before and after: protecting the customer, choosing and verifying the fix, and changing the system so the problem does not come back.
