# KPI Definitions & Conversion Standards (Plain-English Analytics Spec)

**Portfolio area:** Data & Business Intelligence
**Status:** Experience
**Owner:** Nadia L. Krause, Field Operations Manager

> This folder holds the plain-English business logic behind my field analytics. It replaces an earlier SQL starter exercise, so every rule can be read, reviewed, and governed without writing code.

## Overview

I lead a multi-state retail field operations team across 13 markets in Georgia, Alabama, and Tennessee. Every day and every week I turn Power BI and CRM data into reporting that supports coaching, recognition, and leadership updates. Reliable reporting starts with clear definitions. This page sets out, in plain English, what each core metric means, how conversion is calculated, and how I handle the edge cases that can quietly distort a report.

## Core Metric Definitions

| Metric | Plain-English Definition |
|---|---|
| **Visits** | Store visits that were completed by a field rep during the reporting period. Visits that were started, canceled, or voided do not count. |
| **Engagements** | Customer interactions recorded by a field rep during completed visits. Engagements are the base that conversion is measured against. |
| **Units Sold** | Units of product sold by a field rep during completed visits. |
| **Conversion Rate** | Units Sold divided by Engagements, expressed as a percentage. |

### Why I Calculate Conversion Directly

I calculate conversion myself as Units Sold divided by Engagements, and I do not rely on a pre-built conversion tile in the dashboard. There are three reasons for that:

1. **The denominator is explicit.** Anyone reading the report can see exactly how the rate was produced and check it against the two source numbers.
2. **The definition stays the same everywhere.** Daily, weekly, regional, and national reports all use the same calculation, so results can be compared fairly across reps, markets, and time periods.
3. **Dashboard changes do not change my standard.** When dashboard pages or filters change, my definition stays fixed, so a change in the tool never quietly becomes a change in the metric.

## Data-Quality & Edge-Case Rules

| Situation | Rule |
|---|---|
| **Zero-activity days** | If a rep has no engagements for the period, I never divide by zero. The conversion rate is reported as "no activity" instead of 0% or a guessed number. |
| **Open or vacant markets** | An open market stays in the report as its own row, with dashes in every column. It is never dropped, so coverage gaps stay visible to leadership. |
| **Reps with no data** | In national readouts, every rep is included. Reps with no activity are listed at the end with dashes rather than left out. |
| **Missing data** | If a number is not posted or cannot be confirmed, it is shown as a dash or "not available." It is never estimated. |
| **Channel completeness** | Before reading any totals, I confirm that every active channel is selected. If the combined view is incomplete, I pull each channel separately, add them up, and say so in the report. |
| **Date range** | Daily reports cover the previous day. Weekly reports cover Monday through Sunday. The date range is confirmed before any numbers are read. |
| **Read-only reporting** | Reporting is read-only in Power BI. Nothing in the source dashboard is changed. |

## Synthetic Data Example

The table below uses made-up numbers to show how these rules work. It does not reflect any real rep, market, or result.

| Rep or Market | Visits | Engagements | Units Sold | Conversion Rate | How to Read It |
|---|---|---|---|---|---|
| Rep 1 (Market A) | 9 | 180 | 90 | 50.0% | 90 divided by 180 |
| Rep 2 (Market B) | 8 | 150 | 60 | 40.0% | 60 divided by 150 |
| Rep 3 (Market C) | 0 | 0 | 0 | No activity | Zero engagements, so no rate is calculated |
| Open Market | - | - | - | - | Open row kept in the report with dashes |

## How I Govern This Without Code

- **Daily review.** In the daily readout I check the date range, confirm every active channel was included, and look for "no activity" and open-market rows to make sure none were dropped.
- **Weekly review.** In the weekly recap I confirm that conversion was calculated from Units Sold and Engagements for every rep, and that regional and national reports follow the same rules.
- **Change control.** When a dashboard page or filter changes, I update the written rules first, then apply them to the next report, so the definitions stay documented.
- **Approval.** Every report is reviewed by me before it is shared.

## Related Pages

- [Weekly KPI Scorecard Validation & Reporting Checks](../python-analytics/README.md)
- [Responsible AI Governance](../responsible-ai-governance/)

*All descriptions are sanitized and all data is synthetic. No employer, client, program, or team member names, internal links, or proprietary figures are included.*
