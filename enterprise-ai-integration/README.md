# Cross-Platform Workflow Handoffs & System Governance (Plain-English Spec)

**Portfolio area:** Enterprise Technology Integration
**Status:** Experience
**Owner:** Nadia L. Krause, Field Operations Manager

> This folder documents how I coordinate real operational work across enterprise platforms without custom API code. It replaces an earlier mock API script, so the handoffs can be read and governed in plain English.

## Overview

My field operations work runs across several business systems: performance dashboards, the CRM, the HR system, the corporate expense-card platform, and Microsoft 365. I coordinate a team of AI agents that works inside these systems through the browser, gathers facts, checks for exceptions, and prepares drafts. Each handoff from one system or agent to the next follows written rules, and every output stops at my review before anything goes out.

## Systems Connected Through Workflow Handoffs

| System | What It Is Used For | Access Model |
|---|---|---|
| **Power BI** | Daily and weekly performance readouts, regional and national, and recognition scorecards | Read-only |
| **CRM / Salesforce** | Visit scheduling and coverage checks, afternoon overtime watch, evening zero-punch check, and receipt photo lookups in end-of-shift survey responses | Read-only by default. Schedule or record changes are drafted for my approval. |
| **HRIS / Workday** | Team roster, markets, start dates, and onboarding status | Read-only lookups |
| **Corporate Expense-Card Platform** | Missing-receipt audits and matching missing receipts to photos reps already submitted | The only write is attaching a matched receipt under strict match rules. Unclear matches come to me first. Transactions are never approved, rejected, tagged, or annotated by an agent. |
| **Microsoft 365 / SharePoint** | Daily Work Log, SOP Register, Team Knowledge Hub, and Outlook and Teams drafts | Drafts held for my review. Nothing is sent, shared, or published without my approval. |

## How Facts Move Through a Handoff

```mermaid
flowchart LR
    subgraph SOURCES["Source Systems"]
        P["Power BI"]
        S["CRM / Salesforce"]
        W["HRIS / Workday"]
        E["Corporate Expense-Card Platform"]
        M["Microsoft 365 / SharePoint"]
    end

    P --> A["Specialist Agents<br/>read facts, check for exceptions,<br/>prepare drafts"]
    S --> A
    W --> A
    E --> A
    M --> A

    C["Lead Operations Coordinator<br/>routes scheduled routines"] --> A
    A --> G{{"Human Review Gate<br/>Nadia reviews and approves"}}

    G -- "approved" --> O["Report shared, schedule updated,<br/>or message sent"]
    G -- "changes needed" --> C
```

Facts move from the source systems to the specialist agent that owns that area. The agent organizes them and prepares a draft. The draft waits at the Human Review Gate, where I decide whether it is approved, needs changes, or should be held.

## Example Handoffs

| Handoff | How It Works | Where It Stops |
|---|---|---|
| **Roster to scheduling** | Roster facts from the HR system, such as who is active, who has left, and when new hires start, help the scheduling agent spot visits still assigned to departed reps and open markets that need coverage. | Schedule plans are proposals until I approve them. |
| **CRM to expense receipts** | Transactions missing a receipt on the expense-card platform are matched to receipt photos reps already submitted in the CRM. A match needs the same amount plus the same store or city. | If the card or time does not match, I am asked before anything is attached. |
| **CRM to time compliance** | Afternoon overtime and evening missed-punch checks in the CRM surface exceptions the same day. | Exceptions are reported to me, not acted on. |
| **Power BI to recognition and coaching** | Daily and weekly readouts and scorecards are prepared from Power BI using fixed metric definitions. | Every readout and scorecard is reviewed by me before it is shared. |
| **Communications to the work log** | Emails, meetings, calls, and team messages are summarized into my Daily Work Log, along with what the agents did that day. | End-of-day recaps go to my own address only. |

## Technical Boundary & Security Model

- **Browser-assisted, not API-based.** This is browser-assisted workflow orchestration, not a production API integration. Agents work inside each system's web application through the browser, and no custom code connects the systems.
- **Human sign-in through browser handoff.** I complete every sign-in myself through a browser screen handoff. Agents never store, type, or handle my passwords. If a system is signed out, the agent stops, reports the block, and opens one sign-in request for me.
- **Read-only defaults on reporting systems.** Reporting agents read dashboards and records without changing them. Allowed writes are narrow and defined, such as attaching a clearly matched receipt.
- **Zero automated external sends.** No agent sends, posts, or publishes anything to the team or anyone outside without my explicit approval. Drafts stay drafts until I say to send.
- **Plain-English governance.** Every handoff is governed by written rules, checklists, and review steps that I maintain without writing code.

## Related Pages

- [AI Agent Development: 14-Agent Architecture](../ai-agent-development/README.md)
- [Approval Gate Playbook](../responsible-ai-governance/approval-gate-playbook.md)

*All descriptions are sanitized. No employer, client, program, or team member names, internal links, card numbers, or proprietary figures are included.*
