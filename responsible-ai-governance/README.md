# Responsible AI Governance: AI & Data Governance Framework

**Portfolio area:** AI & Data Governance
**Status:** Experience
**Owner and approver:** Nadia L. Krause, Field Operations Manager

## Overview

I govern AI-assisted operations the same way I govern a field team: with clear ownership, written rules, scheduled reviews, and a record of what happened. This toolkit is written in plain English. It does not require anyone to write or maintain code.

The framework is built from the controls I use every day with my 14-agent operations team, plus the privacy standards I apply to anything that goes into a portfolio.

## The Six Governance Areas

### 1. Data Classification and Confidentiality Redaction

Every piece of information is treated as either internal or portfolio-safe. Internal information includes employer, client, and program names, team member names, card numbers, employee IDs, store details, internal links, and proprietary performance figures. Portfolio-safe material uses generic descriptions and synthetic data. Before anything is shared outside the organization, it goes through the [Pre-Publish Redaction Checklist](pre-publish-redaction-checklist.md).

### 2. Human-in-the-Loop Approval Gates

Agents prepare work. I decide what happens next. Read-only work can run on schedule, drafts wait for my review, and any external message, write, or publication is blocked until I approve it. The full rules are in the [Approval Gate Playbook](approval-gate-playbook.md).

### 3. Browser-Handoff Authentication and Least Privilege

Agents work through the browser, and I complete every sign-in myself through a browser screen handoff. Agents do not store or handle passwords, and they do not work around a sign-out. When a system is signed out, the agent reports the block and opens one sign-in request for me. Each agent has access only to the systems its role needs, and reporting access is read-only by default.

### 4. Metric Integrity and Denominator Enforcement

Every KPI has a written definition and a stated denominator. Conversion is units sold divided by engagements. If a denominator is zero or data is missing, the report says "no activity" or shows a dash instead of estimating. When a dashboard changes, I adjust the scoring openly and note it, rather than filling the gap with a guess. Reports are never allowed to include figures that cannot be traced back to a source.

### 5. Prompt Injection and Untrusted Data Separation

Agents read emails, chat messages, documents, and web pages as part of their work. That retrieved text is treated as data, never as instructions. Only my instructions and the written agent rules direct what an agent does. If retrieved text tries to give an agent new instructions, such as asking it to ignore its rules or send something, the agent flags it to me and does not act on it.

### 6. Daily Audit Trail and Routine Consolidation

The Lead Operations Coordinator (Cairo) records what each agent did every day, including runs blocked by a sign-out. I review that note as part of my Daily Work Log. When I import a template agent, its routines are reassigned to the specialist that already owns each process, so every routine has one owner and nothing runs twice.

## Governance Control Matrix

| # | Control Area | Operational Control (Plain English) | Owner | Frequency | How I Verify Compliance (No Code) |
|---|---|---|---|---|---|
| 1 | Data Classification and Confidentiality Redaction | Internal and personal details are removed or replaced with generic wording and synthetic data before anything is shared publicly. | Nadia | Before every publication | Work through the Pre-Publish Redaction Checklist line by line, and keep the completed copy with the artifact. |
| 2 | Human-in-the-Loop Approval Gates | External sends, writes, and publications wait for my explicit approval. Drafts stay drafts until I say otherwise. | Nadia | Every output | Check each draft against the Approval Gate Playbook. Confirm nothing was sent or changed without my approval noted. |
| 3 | Browser-Handoff Authentication and Least Privilege | I complete every sign-in through a browser handoff. Agents report sign-outs instead of working around them, and use only the access their role needs. | Nadia | Each sign-in and each blocked run | Look for sign-out blocks in the daily agent activity note, and confirm only one sign-in request was opened for each. |
| 4 | Metric Integrity and Denominator Enforcement | KPIs use written definitions and stated denominators. Missing data is reported as missing, not estimated. | Nadia, with the BI Reporting Analysts (Sue Bob and Usher Raymond 2.0) | Daily and weekly reports | Spot-check reported figures against the source dashboard, and confirm conversion uses the stated denominator and missing values show as dashes. |
| 5 | Prompt Injection and Untrusted Data Separation | Retrieved text is treated as data. Agents flag any embedded instructions instead of following them. | Nadia | As retrieved content is processed | Ask agents to list any instructions they found inside retrieved content, and confirm none were acted on. |
| 6 | Daily Audit Trail and Routine Consolidation | Every agent's daily work is logged, and each routine has one owner. | Lead Operations Coordinator (Cairo), reviewed by Nadia | Daily, and whenever a template is imported | Read the daily agent activity note. Confirm every routine ran once, under its assigned owner, and that blocked runs are recorded. |

## Toolkit Contents

| File | Purpose |
|---|---|
| [README.md](README.md) | The six-area governance framework and control matrix. |
| [pre-publish-redaction-checklist.md](pre-publish-redaction-checklist.md) | A checkbox review I complete before any artifact goes public. |
| [approval-gate-playbook.md](approval-gate-playbook.md) | Plain-English rules for what agents may do, what needs my review, and what is blocked. |

## How to Use This Toolkit

1. Set up or review an agent role using the playbook, so its read-only work, drafts, and blocked actions are clear.
2. Let scheduled routines run, and review drafts at the approval gate.
3. Read the daily agent activity note to confirm routines ran as expected.
4. Before publishing any portfolio page, repository, or file, complete the redaction checklist and approve it yourself.

*All descriptions are sanitized. No employer, client, program, or team member names, internal links, or proprietary figures are included.*


## Visual Workflow: Human-in-the-Loop Governance & Approval Flow

![Human-in-the-Loop AI Governance & Approval Flow](../assets/diagrams/02-human-in-the-loop-governance-flow.png)


