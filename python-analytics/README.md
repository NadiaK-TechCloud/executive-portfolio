# Weekly KPI Scorecard Validation & Reporting Checks (Plain-English Spec)

**Portfolio area:** Data & Business Intelligence
**Status:** Experience
**Owner:** Nadia L. Krause, Field Operations Manager

> This folder documents the plain-English validation and scoring rules behind my weekly recognition and coaching scorecard. It replaces an earlier Python starter script, so the rules can be governed in plain English without writing code.

## Overview

The KPI scorecard gives me an objective way to recognize top performers and focus coaching across my team. It is filled for the daily readout and the Monday weekly recap, at both regional scope (my 13 markets across Georgia, Alabama, and Tennessee) and national scope (every state in the program). This page explains how the scorecard is structured, how I keep scoring consistent, and the checks I run before any scorecard or recap is shared.

## Scorecard Structure

The scorecard is a weighted 100-point score, capped at 100. It covers five areas of field performance:

| Area | What It Measures |
|---|---|
| **Visits per week** | Whether the rep completed the expected number of store visits for the week. |
| **Visit attainment** | How completed visits compare with the rep's scheduled visits. |
| **Sales per visit** | Units sold per completed visit. |
| **Engagements per visit** | Customer interactions per completed visit. |
| **Conversion** | Units Sold divided by Engagements, using the definition in [KPI Definitions & Conversion Standards](../sql-analytics/README.md). |

Target goals and point weights are internal and are not shown here. Started, canceled, and void visits do not count toward visits.

## Consistency Rules

- **One standard for every scope.** Regional and national scorecards use the same areas, the same conversion definition, and the same counting rules, so scores can be compared fairly.
- **Every rep is included.** National scorecards list every rep. Reps with no activity are listed at the end with dashes.
- **Open markets stay visible.** Open markets appear as open rows with dashes and are not scored.
- **No estimated values.** A missing number is shown as a dash, never filled in with a guess.

### Handling Partial-Data Changes

When the source dashboard changes, I adjust the scorecard openly instead of estimating the missing data. For example, when a per-employee schedule view was removed from Power BI, visit attainment could no longer be scored. Rather than estimate it, I:

1. Reduced the maximum possible points by the points that area was worth, so reps were scored only on what could be measured.
2. Showed visit attainment as a dash.
3. Added a clear footnote explaining why the maximum changed.

This keeps the scorecard honest and lets anyone reading it understand exactly what was scored.

## Pre-Release Validation Checklist

Before any daily readout, weekly scorecard, or end-of-month coaching recap is shared, I confirm:

- [ ] The date range is correct (previous day for daily, Monday through Sunday for weekly, the full month for end-of-month recaps).
- [ ] Every active channel is selected. If the combined view is incomplete, each channel was pulled separately, added up, and noted in the report.
- [ ] Conversion was calculated as Units Sold divided by Engagements for every rep.
- [ ] There are no impossible numbers, such as units sold exceeding engagements or negative counts.
- [ ] Reps with zero engagements show "no activity" instead of a conversion rate.
- [ ] Roster changes are reflected, including new hires, departures, and open markets.
- [ ] Open markets and reps with no data appear with dashes and were not dropped.
- [ ] If the scoring maximum changed, the reduced maximum, dashes, and footnote are all in place.
- [ ] No confidential details appear where they do not belong.
- [ ] I have reviewed the final version myself.

## Synthetic Weekly Scorecard Example

The table below uses made-up territories and numbers for demonstration only.

| Territory | Visits | Engagements | Units Sold | Conversion Rate | Score | Validation Status |
|---|---|---|---|---|---|---|
| Territory A | 9 | 180 | 90 | 50.0% | Scored | Pass: all checks complete |
| Territory B | 10 | 200 | 80 | 40.0% | Scored | Pass: all checks complete |
| Territory C | 0 | 0 | 0 | No activity | Not scored | Pass: reported as no activity |
| Open Market | - | - | - | - | - | Pass: open row kept with dashes |

## Why This Matters

Consistent scoring rules build trust on both sides of the scorecard. Frontline reps know they are measured the same way every week and can see exactly how their score was reached. Senior leadership can rely on the numbers because the definitions, the checks, and any changes to the scoring are written down and disclosed. When the data changes, saying so openly protects that trust better than filling in a gap with an estimate.

## Related Pages

- [KPI Definitions & Conversion Standards](../sql-analytics/README.md)
- [Responsible AI Governance](../responsible-ai-governance/)

*All descriptions are sanitized and all data is synthetic. No employer, client, program, or team member names, internal links, or proprietary figures are included.*
