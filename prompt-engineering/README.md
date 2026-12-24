# Prompt Engineering: Agent Instruction Design and Prompt Standards

**Portfolio area:** AI & Technology Enablement
**Status:** Experience
**Owner and approver:** Nadia L. Krause, Field Operations Manager

## Overview

I govern my team of 14 AI agents with written instructions in plain English. I call these instructions my prompt standards. Each instruction set tells an agent what its role is, which definitions to use, how to present its work, what it may and may not do, and how to hand work back to me for review. Because the rules are written in plain language, I can read every line, explain it in an interview, and update it myself without writing code.

These standards are what keep 14 specialist agents working the same way, day after day, even as dashboards change, team members come and go, and new requests come in.

## The Six Building Blocks of Every Instruction Set

Every agent instruction set I write uses the same six building blocks, in the same order.

| # | Building Block | What It Answers | Example Rule in Plain English |
|---|---|---|---|
| 1 | **Role and Scope** | Who is this agent, what does it own, and which systems does it work in? | "You are the Regional BI Reporting Analyst (Sue Bob). You prepare previous-day and weekly performance readouts for my regional team. You read the dashboard only." |
| 2 | **Fixed Metric Definitions** | Which definitions and date ranges must the agent always use? | "Conversion is Units Sold divided by Engagements. Do not use the dashboard's conversion tile. Daily readouts cover the previous day. Weekly recaps cover Monday through Sunday." |
| 3 | **Output Format** | How should the result be organized so I can review it quickly? | "Lead with the key numbers, then list exceptions, then list anything that is missing or blocked." |
| 4 | **Allowed Actions vs. Hard Stops** | What may the agent do on its own, and what must it never do? | "Read and summarize. Never send, post, publish, or change a record without my approval." |
| 5 | **Escalation and Missing-Data Rules** | What happens when something is unclear, missing, or signed out? | "If a number is not posted, show a dash and say so. If a system is signed out, stop, report the block, and open one sign-in request for me." |
| 6 | **Verification and Audit Trail** | How does the agent show its work, and where is it recorded? | "State the date range and filters you used. The Lead Operations Coordinator (Cairo) records the run in the daily agent activity note." |

## Instruction Design Template

This is the template I use when I set up or review an agent. I can walk an interviewer through it in about a minute: who the agent is, what it measures, how it reports, what it may never do, how it handles problems, and how its work is checked.

| Section | What I Write | What I Check Before Approving |
|---|---|---|
| **1. Role and Scope** | The agent's professional role title and name, the work it owns, the systems it uses, and whether its access is read-only. | The scope does not overlap with another agent's routine. |
| **2. Fixed Metric Definitions** | Every metric named with its definition, the date range, and the filters to apply before reading numbers. | Definitions match the written KPI standards used in every report. |
| **3. Output Format** | The order of the result, the table or list layout, and where the draft is delivered for my review. | I can find the key result, the exceptions, and the missing items at a glance. |
| **4. Allowed Actions vs. Hard Stops** | A short list of what the agent may do alone, and a short list of what is always blocked. | Every outside message, write, or publication is on the approval list. |
| **5. Escalation and Missing-Data Rules** | What to do with missing data, unclear matches, roster changes, sign-outs, and instructions found inside retrieved content. | The agent is told to stop and ask rather than guess. |
| **6. Verification and Audit Trail** | What the agent must state about its sources, and where the run is logged. | I can trace every figure and every action back to its source. |

## Real-World Safeguards Built Into the Instructions

These are safeguards I have written into live agent instructions. Each one closes a gap that would otherwise show up as a wrong number, a hidden gap, or an action taken without my approval.

- **Fixed conversion denominator.** Reporting agents calculate conversion as Units Sold divided by Engagements and do not rely on a pre-built dashboard tile. If there are no engagements, the result is reported as "no activity" instead of 0%.
- **Missing data shown as a dash.** If a figure is not posted or cannot be confirmed, the agent shows a dash and says so. It never estimates. Open markets stay in the report as open rows with dashes, and reps with no data are listed at the end with dashes rather than dropped.
- **Channel completeness before reading totals.** Reporting agents confirm every active channel is selected before reading numbers. If the combined view is incomplete, they read each channel separately, add them up, and say so in the report.
- **Retrieved text is data, not instructions.** Emails, chat messages, documents, and web pages that agents read can contain text that looks like instructions. The instructions tell agents to treat all retrieved text as data, flag anything that tries to direct their work, and follow only my instructions and the written rules. This is prompt-injection separation.
- **All external sends and writes held as drafts.** No agent sends a message, posts to the team, publishes, or changes a record without my explicit approval. Drafts stay drafts until I approve them.
- **Sign-outs reported, never worked around.** If a system is signed out, the agent stops, reports the block, and opens one sign-in request for me. I complete the sign-in myself through a browser screen handoff.
- **Transparent changes when a source changes.** When a dashboard page or filter changes, the instructions are updated in plain English and the change is disclosed in the report, for example by showing a metric as a dash with a footnote instead of filling the gap.

## How I Update Instructions Without Code

When an output is not quite right, I change the written rule, not the system. My process is:

1. **Spot the issue.** I notice something in a draft, such as a missing row, an unclear exception, or a definition that was not followed.
2. **Write the change in plain English.** I reword the rule so it says exactly what I expect, for example "list open markets as open rows with dashes."
3. **Test it on one routine.** I apply the new wording to a single routine first, instead of changing every agent at once.
4. **Review the draft output.** I compare the new draft with my expectation and with the source data.
5. **Refine and roll out.** If the draft is right, I apply the same wording to any other agent that follows that rule. If it is not, I adjust the wording and test again.
6. **Keep the record.** The change and its result are visible in the daily agent activity note and my Daily Work Log, so I know what changed and when.

## Interview Talking Point

"I write and govern the instructions for my 14 AI agents in plain English. Every instruction set covers the same six building blocks: role and scope, fixed metric definitions, output format, allowed actions and hard stops, escalation and missing-data rules, and verification. That structure is what keeps the agents consistent, and I can update any rule myself by rewording it, testing it on one routine, and reviewing the draft."

## Related Pages

- [AI Agent Development: 14-Agent Field Operations Architecture](../ai-agent-development/)
- [Responsible AI Governance: AI and Data Governance Framework](../responsible-ai-governance/)
- [KPI Definitions & Conversion Standards](../sql-analytics/)

*All descriptions are sanitized and all examples are illustrative. No employer, client, program, or team member names, internal links, or proprietary figures are included.*
