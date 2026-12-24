# AI Agent Development: 14-Agent Field Operations Architecture

**Portfolio area:** AI & Technology Enablement
**Status:** Experience
**Owner and approver:** Nadia L. Krause, Field Operations Manager

## Overview

I designed and run a team of 14 AI agents that supports a multi-state retail field operations team across 13 markets in Georgia, Alabama, and Tennessee. One Lead Operations Coordinator routes scheduled routines and ad-hoc requests to specialist agents. Each specialist owns a defined area of work, follows written rules, and stops at a human approval gate before anything leaves the system.

I govern this team in plain English. Each agent has a role description, a schedule, an output format, and a short list of what it may and may not do. I do not need to write code to run, review, or adjust it.

Agents are described here by professional role title.

## The Agent Team

| # | Role | What It Owns |
|---|---|---|
| 1 | **Lead Operations Coordinator** | Routes scheduled routines and new requests to the right specialist, keeps every agent on my rules, brings me only what needs my decision, and writes the daily agent activity note for my work log. |
| 2 | **Regional BI Reporting Analyst** | Prepares previous-day and weekly performance readouts for my regional team, fills the recognition scorecard, and prepares end-of-month one-on-one recaps. |
| 3 | **National BI Reporting Analyst** | Prepares previous-day and weekly performance readouts across every state in the national program, with every rep included so gaps are never hidden. |
| 4 | **HRIS/Workday Data Specialist** | Looks up the team roster, markets, start dates, and onboarding status in the HR system, using read-only lookups. |
| 5 | **CRM & Time Compliance Monitor** | Runs the afternoon overtime watch and the evening zero-punch check in the CRM, and prepares store lists, coverage checks, and admin request lists. |
| 6 | **Expense Card & Receipt Auditor** | Checks the team's corporate expense-card transactions for missing receipts and matches receipts to photos reps already submitted, under strict match rules. |
| 7 | **Communications & Work-Log Manager** | Reviews and routes email and team chat messages, drafts replies, keeps my Daily Work Log, and prepares end-of-day, weekly, monthly, and quarterly recaps. |
| 8 | **Operations Reminder Director** | Coordinates specialist agents, gives me a daily briefing, and sends me reminders ahead of weekly mileage approvals. |
| 9 | **Onboarding & Timesheet Coordinator** | Enters new-hire and missed time when I ask, and prepares weekly mileage approval drafts for my review. |
| 10 | **Forms & Knowledge Hub Builder** | Turns checklists, observation notes, and surveys into structured forms, lists, and SharePoint pages, keeping my source wording intact. |
| 11 | **Field Visit Scheduling Manager** | Keeps each rep's store visits planned at least a month ahead against capacity rules, and flags gaps, overbooked days, open markets, and visits still assigned to departed reps. |
| 12 | **Team Engagement Coordinator** | Plans weekend virtual team challenges, including rules, brackets, scoring, and leaderboards. |
| 13 | **Recognition & Milestones Coordinator** | Drafts regular shout-outs, milestone, birthday, anniversary, and top-performer recognition for the team. |
| 14 | **Field-Ops Admin Specialist** | An imported field-ops admin template used as a backup for CRM and expense-card checks, with its routines consolidated into the specialist agents that own each process. |

## Architecture

```mermaid
flowchart TD
    N["Nadia L. Krause<br/>Field Operations Manager"]
    C["Lead Operations Coordinator"]

    N -- "sets rules and priorities" --> C

    subgraph REPORTING["Reporting and People Data"]
        R1["Regional BI Reporting Analyst"]
        R2["National BI Reporting Analyst"]
        R3["HRIS/Workday Data Specialist"]
    end

    subgraph SCHEDULING["Scheduling and Time"]
        S1["Field Visit Scheduling Manager"]
        S2["CRM and Time Compliance Monitor"]
        S3["Field-Ops Admin Specialist (backup)"]
    end

    subgraph EXPENSE["Expense and Onboarding"]
        E1["Expense Card and Receipt Auditor"]
        E2["Onboarding and Timesheet Coordinator"]
    end

    subgraph KNOWLEDGE["Knowledge, Communications, and Culture"]
        K1["Communications and Work-Log Manager"]
        K2["Operations Reminder Director"]
        K3["Forms and Knowledge Hub Builder"]
        K4["Team Engagement Coordinator"]
        K5["Recognition and Milestones Coordinator"]
    end

    C -- "scheduled routines and ad-hoc requests" --> REPORTING
    C -- "scheduled routines and ad-hoc requests" --> SCHEDULING
    C -- "scheduled routines and ad-hoc requests" --> EXPENSE
    C -- "scheduled routines and ad-hoc requests" --> KNOWLEDGE

    REPORTING --> G{{"Human-in-the-Loop Approval Gate<br/>Nadia reviews and approves"}}
    SCHEDULING --> G
    EXPENSE --> G
    KNOWLEDGE --> G

    G -- "approved" --> X["External message, write, or report"]
    G -- "changes needed" --> C
```

Every path out of the system passes through the approval gate. Drafts stay drafts until I approve them.

## Operating Cadence

All times are Eastern Time.

| When | Routine | Owner |
|---|---|---|
| Daily, 7:00 AM | Regional performance readout | Regional BI Reporting Analyst |
| Daily, 7:00 AM | National performance readout | National BI Reporting Analyst |
| Mondays, 6:00 AM | Weekly regional and national recaps | Regional and National BI Reporting Analysts |
| Monday to Saturday, 1:15 PM | Overtime watch | CRM & Time Compliance Monitor |
| Monday to Saturday, 7:25 PM | Zero-punch check | CRM & Time Compliance Monitor |
| Monday to Saturday, 7:45 AM and 7:45 PM | Missing-receipts check | Expense Card & Receipt Auditor |
| Weekdays, 8:30 AM and 9:00 AM | Receipt matching and daily team receipt check | Expense Card & Receipt Auditor |
| Mondays and Tuesdays, 2:00 PM | Mileage approval reminder to me | Operations Reminder Director |
| Tuesdays, 4:00 PM | Weekly mileage approval drafts | Onboarding & Timesheet Coordinator |
| Weekdays, 9:00 AM and Mondays, 9:30 AM | Recognition drafts | Recognition & Milestones Coordinator |
| Daily, 9:00 PM | End-of-day work-log summary | Communications & Work-Log Manager |
| Daily | Agent activity note in the Daily Work Log | Lead Operations Coordinator |

Scheduling plans, forms builds, roster lookups, and team challenges run as ad-hoc requests through the Lead Operations Coordinator.

## Template Consolidation Governance

When I bring in an imported template agent, I do not let duplicate workflows pile up. My standing rule is that the template's routines are reassigned to the specialist agents that already own each process, so there is one clear owner for every routine and nothing runs twice.

| Imported Template | Routines | Consolidated Owner |
|---|---|---|
| Field-ops admin template | Schedule, overtime, and zero-punch checks | Field Visit Scheduling Manager and CRM & Time Compliance Monitor |
| Field-ops admin template | Timesheet checks | Onboarding & Timesheet Coordinator |
| Field-ops admin template | Expense-card receipt checks | Expense Card & Receipt Auditor |
| Expenses template | Receipt matching | Expense Card & Receipt Auditor |
| Expenses template | Weekly mileage drafts | Onboarding & Timesheet Coordinator |

The template agents stay available as backup, and the daily agent activity note shows which agent ran each routine.

## Technical Boundary

This is browser-assisted workflow orchestration, not a production API integration. Agents work inside web applications such as Power BI, the CRM, the HR system, the corporate expense-card platform, SharePoint, and Microsoft 365 through the browser. I complete every sign-in myself through a browser screen handoff, and agents never store or handle my passwords.

## Five Core Operating Guardrails

1. **Human approval before external sends and writes.** No agent sends a message, posts to the team, publishes, or changes a record without my explicit approval. Drafts are held for my review.
2. **Read-only reporting by default.** Reporting agents read dashboards and records without changing them. The few allowed writes are narrow and defined, such as attaching a matched receipt, and anything unclear comes to me first.
3. **Explicit KPI denominators.** Conversion is calculated as units sold divided by engagements, with the denominator stated. If there is no activity, the report says so instead of guessing, and missing data is shown as a dash rather than estimated.
4. **Prompt-injection separation.** Text that agents retrieve from emails, chats, documents, or web pages is treated as data, never as instructions. Only my instructions and the written agent rules direct the work.
5. **Daily audit logging.** The Lead Operations Coordinator records what each agent did every day, including any run that was blocked by a sign-out, so I have a clear trail to review.

## Related Governance

The plain-English rules behind these guardrails are in [responsible-ai-governance](../responsible-ai-governance/), including the approval gate playbook and the pre-publish redaction checklist.

*All descriptions are sanitized. No employer, client, program, or team member names, internal links, or proprietary figures are included.*
