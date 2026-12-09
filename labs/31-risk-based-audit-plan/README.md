# Lab 31: Risk-Based IT Audit Plan

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Prairie Electric Cooperative |
| **Industry** | Electric utility |
| **Environment** | Member-owned utility, 60,000 meters, SCADA, SAP billing, Microsoft 365, a small internal audit team of 2 |
| **Your role** | IT audit manager |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Prairie's new audit committee chair asked why the IT audit plan is the same every year. The internal audit team audits whatever was audited last year, while ransomware, the new billing system and NERC CIP obligations never make the plan.

## The ask
> "Build next year's IT audit plan based on risk, and show me why each audit made the cut."

## Regulatory & framework landscape
- **IIA Global Internal Audit Standards (effective 2025):** risk-based planning, audit charter, independence.
- **ISACA ITAF:** IT audit and assurance framework (CISA's own professional standards).
- **NERC CIP:** cyber standards for bulk electric system assets.

## Industry controls to know
- Audit universe (every auditable entity)
- Risk scoring of each entity
- Audit charter and independence
- Coverage cycle (high risk annually, low risk every 3 years)

## Your engagement tasks
1. Build `audit_universe.csv` with 15 auditable entities (SCADA, billing, AD, backups, vendor mgmt, change mgmt, etc.) and risk factors: impact, complexity, time since last audit, regulatory exposure, recent changes.
2. Write `plan.py` that weights the factors, ranks the entities, and fits the top ones into **400 audit hours** (each entity has an hours estimate).
3. Output `AUDIT_PLAN.md` with planned audits, hours and rationale, plus a deferred list with the accepted risk.
4. Add a half-page `AUDIT_CHARTER.md` covering purpose, authority, independence (reporting line to the audit committee) and scope.

## Client deliverable
Risk-ranked audit plan and audit charter for the audit committee.

## Tools
Python, CSV, Markdown

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance |
| **CISA** | D1 Information System Auditing Process · D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Risk-based audit planning
- Audit charter and independence
- Audit universe and coverage

**Practice question** (my own exam-style question, not from an official question bank):

What should be the PRIMARY basis for an annual IT audit plan?

- **A.** Management requests
- **B.** A risk assessment
- **C.** Available auditor skills
- **D.** Prior year's audit plan

<details><summary>Answer</summary>

**B.** Audit effort should go where the risk is. This is a core CISA Domain 1 principle.
</details>

## Interview talking point
"I built a risk-based IT audit plan for a utility, ranking 15 auditable entities by weighted risk and fitting them into a 400-hour budget."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
