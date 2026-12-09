# Lab 25: Board Memo & Cost Audit

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Keystone Civil Builders (NYSE-listed) |
| **Industry** | Construction & engineering |
| **Environment** | Public company, multi-cloud estate assessed in Labs 16–23 (treated as Keystone's for this exercise) |
| **Your role** | Advisory manager |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Keystone's audit committee meets next week. Under the SEC's cybersecurity disclosure rules, the board must oversee cyber risk, and material incidents go on Form 8-K. The CFO also wants proof that cloud spend is under control.

## The ask
> "One page: where are we exposed, what do you recommend, and what does it cost?"

## Regulatory & framework landscape
- **SEC cybersecurity disclosure rules (2023):** Form 10-K Item 1C risk management & governance, Form 8-K Item 1.05 material incidents.
- **NACD Director's Handbook on Cyber-Risk Oversight**
- **FinOps / cloud cost governance**

## Industry controls to know
- Board-level risk reporting
- Materiality assessment process
- Cloud cost guardrails

## Your engagement tasks
1. Pick the 3 most important findings from Labs 18–23 and translate each into business impact (operations, legal, financial, reputation).
2. Write `BOARD_MEMO.md` (one page): situation, top 3 risks, recommendations with cost/effort, and the decision requested.
3. Run `./scripts/cost-sweep.sh all`, then screenshot $0.00 on each billing page.
4. Add a 'Cloud cost governance' paragraph to the memo describing the guardrails you used.

## Client deliverable
Board-ready memo with proof of $0 spend.

## Tools
Markdown, cost-sweep.sh, billing consoles

## 🚨 Final cost check
- [ ] `cost-sweep.sh all` is clean
- [ ] Every Azure/GCP trial resource is deleted
- [ ] Calendar reminders set for +1, +7 days and trial-expiry dates

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance · D4 Incident Management |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Board accountability for governance
- Materiality and disclosure
- Communicating risk to executives

**Practice question** (my own exam-style question, not from an official question bank):

Who is ULTIMATELY accountable for information security governance?

- **A.** The internal auditor
- **B.** The CISO
- **C.** The IT director
- **D.** The board of directors / senior management

<details><summary>Answer</summary>

**D.** Governance accountability sits with the board. The CISO manages the program.
</details>

## Interview talking point
"I wrote a one-page audit-committee memo turning cloud findings into business risk under the SEC cyber disclosure rules."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
