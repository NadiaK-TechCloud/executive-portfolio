# Intelligent Automation: Scheduling, Time, and Expense Workflow Automation

**Portfolio area:** Operational Excellence
**Status:** Experience
**Owner and approver:** Nadia L. Krause, Field Operations Manager

## Overview

I run a set of recurring field-operations workflows that keep my 13 markets covered and compliant: performance readouts, store visit scheduling, time compliance checks, expense receipt checks, mileage approval drafts, and daily work-log summaries. Each workflow is assigned to one specialist agent on my 14-agent team, runs on a set schedule or on request, and follows written rules in plain English. Every result that could lead to a message, a record change, or a shared report stops at a human approval gate, where I review it.

I do not write code to run or maintain these workflows. I govern them with schedules, written rules, exception lists, and review steps.

## Core Automated Workflows

All times are Eastern Time.

| Workflow | Schedule (Eastern Time) | Owner Agent | What It Checks or Prepares | Human Approval Gate |
|---|---|---|---|---|
| **Daily performance readouts** | Daily, 7:00 AM | Regional BI Reporting Analyst (Sue Bob) and National BI Reporting Analyst (Usher Raymond 2.0) | Previous-day visits, engagements, units sold, and conversion for my regional team and for the national program, using fixed metric definitions. | I review every readout before it is shared. |
| **Weekly performance recaps** | Mondays, 6:00 AM | Regional BI Reporting Analyst (Sue Bob) and National BI Reporting Analyst (Usher Raymond 2.0) | Monday-through-Sunday recaps and recognition scorecards. | I review every recap and scorecard before it is shared. |
| **Afternoon overtime watch** | Monday to Saturday, 1:15 PM | CRM & Time Compliance Monitor (Poppy Scoville) | Time records in the CRM that show overtime, so it surfaces the same day. | Exceptions are reported to me. Nothing is corrected or communicated by the agent. |
| **Evening zero-punch check** | Monday to Saturday, 7:25 PM | CRM & Time Compliance Monitor (Poppy Scoville) | Reps with a missing clock-in or clock-out for the day. | Exceptions are reported to me for follow-up. |
| **Missing-receipts checks** | Monday to Saturday, 7:45 AM and 7:45 PM | Expense Card & Receipt Auditor (Diamond Princess) | Corporate expense-card transactions for my team that have no receipt attached. | Results come to me. The agent never approves, rejects, tags, or annotates transactions. |
| **Receipt matching and daily team receipt check** | Weekdays, 8:30 AM and 9:00 AM | Expense Card & Receipt Auditor (Diamond Princess) | Card transactions missing a receipt, matched to receipt photos reps already submitted in their CRM end-of-shift survey responses. | Clear matches may be attached. Any unclear match comes to me before anything is attached. |
| **Weekly mileage approval reminders** | Mondays and Tuesdays, 2:00 PM | Operations Reminder Director (Molly Novak) | A reminder to me ahead of weekly mileage approvals, so deadlines do not depend on memory. | Reminders go to me only. |
| **Weekly mileage approval drafts** | Tuesdays, 4:00 PM | Onboarding & Timesheet Coordinator (Lynn) | Weekly mileage approval drafts prepared from my mileage template, with the pay date left blank. | Drafts stay drafts until I say to send. |
| **Month-ahead store visit scheduling and coverage checks** | On request, planned at least a month ahead | Field Visit Scheduling Manager (Kirby) | Each rep's store visits planned against capacity rules, plus flags for gaps, overbooked days, open markets, and visits still assigned to departed reps. | Plans and reassignments are proposals until I approve them. No visit is moved, canceled, or reassigned without my OK. |
| **End-of-day work-log summary** | Daily, 9:00 PM | Communications & Work-Log Manager (Penelope Garcia) | A summary of my day from emails, meetings, calls, and team messages, added to my Daily Work Log. | The recap goes to my own address only. Any other message stays a draft. |
| **Daily agent activity log** | Daily | Lead Operations Coordinator (Cairo) | A note of what each agent did that day, including any run blocked by a sign-out. | I review the note as part of my Daily Work Log. |

## Strict Matching and Exception Rules

Automation is only useful if it is reliable. I wrote strict rules so agents link, flag, and report rather than guess.

### Expense Receipts

- **Clear matches only.** A receipt is linked to a transaction only when the match is clear: the same amount plus the same store or city. If the card or time does not match, the agent asks me before attaching anything.
- **Ambiguous items are flagged.** Anything that does not clearly match goes on an exception list for me. It is never attached automatically.
- **Narrow write access.** The only write the agent makes on the expense-card platform is attaching a clearly matched receipt. It never approves, rejects, tags, or annotates a transaction.
- **Departed reps.** Departed reps are included only for transactions dated on or before their last day.

### Time Compliance

- **Report, do not act.** Overtime and missed-punch exceptions are reported to me. The agent does not correct time records or contact the team.

### Scheduling

- **Capacity rules respected.** Plans follow my capacity rules for visits per day, visits per week, and hours, along with work-day and holiday calendars.
- **Gaps are flagged, not fixed alone.** Open markets, overbooked days, and visits still assigned to departed reps are flagged for me. The agent does not reassign, move, or cancel a visit on its own.
- **Nothing to the team without approval.** The scheduling agent never messages the team without my approval.

### Mileage

- **Missing data is reported.** If the new mileage is not posted yet, the Onboarding & Timesheet Coordinator (Lynn) tells me instead of guessing.
- **Payroll drafts stay with me.** Mileage approval drafts are not sent until I say to send.

## Template Consolidation Rule

When I bring in an imported template agent, I do not let duplicate workflows pile up. My standing rule is that the template's routines are reassigned to the specialist agents that already own each process, so every routine has one clear owner and nothing runs twice. For example, schedule checks from an imported field-ops admin template go to the Field Visit Scheduling Manager (Kirby), overtime and zero-punch checks go to the CRM & Time Compliance Monitor (Poppy Scoville), receipt checks go to the Expense Card & Receipt Auditor (Diamond Princess), and timesheet and mileage work goes to the Onboarding & Timesheet Coordinator (Lynn). Template agents stay available as backup, and the daily agent activity note shows which agent ran each routine.

## Technical Boundary

This is browser-assisted workflow orchestration, not a production API integration. Agents work inside web applications such as Power BI, the CRM, the HR system, the corporate expense-card platform, SharePoint, and Microsoft 365 through the browser. I complete every sign-in myself through a browser screen handoff, and agents never store or handle my passwords. If a system is signed out, the agent stops, reports the block, and opens one sign-in request for me.

## Synthetic Exception Queue Example

The table below shows how exceptions are presented for my review. Every row is made up for demonstration. It does not reflect any real rep, market, or result.

| # | Source Workflow | Rep or Market (Synthetic) | Exception (Synthetic) | Status | Decision Needed From Me |
|---|---|---|---|---|---|
| 1 | Evening zero-punch check | Rep A (Market North) | No clock-out recorded for the day | Flagged for review | Decide whether to follow up with the rep |
| 2 | Receipt matching | Rep B (Market East) | Receipt photo found, but the card or time does not match | Held, not attached | Confirm or reject the match |
| 3 | Month-ahead scheduling | Market West | Open market with visits not yet planned | Flagged for review | Decide how to cover the market |
| 4 | Month-ahead scheduling | Rep C (Market South) | Future visits still assigned to a departed rep | Flagged for review | Approve or adjust a proposed reassignment |

## Interview Talking Point

"I automated the recurring checks across my field operation: performance readouts, scheduling, time compliance, expense receipts, mileage, and my daily work log. Each workflow has one owner agent and written rules, and exceptions come to me in a clear queue. The automation finds the issues. I make the decisions."

## Related Pages

- [AI Agent Development: 14-Agent Field Operations Architecture](../ai-agent-development/)
- [Cross-Platform Workflow Handoffs & System Governance](../enterprise-ai-integration/)
- [Responsible AI Governance: AI and Data Governance Framework](../responsible-ai-governance/)
- [Approval Gate Playbook](../responsible-ai-governance/approval-gate-playbook.md)

*All descriptions are sanitized and all data is synthetic. No employer, client, program, or team member names, internal links, card numbers, or proprietary figures are included.*
