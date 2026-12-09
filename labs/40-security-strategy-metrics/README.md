# Lab 40: Security Strategy & Metrics Dashboard

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Global Relief Alliance |
| **Industry** | Nonprofit / international NGO |
| **Environment** | Donor database, field offices in 12 countries, volunteer laptops, a tight budget |
| **Your role** | Virtual CISO (vCISO) |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
GRA's new board treasurer asked: what's our security strategy, and how would we know if it's working? GRA has a few tools but no strategy, no metrics, and staff who think security slows down field work.

## The ask
> "Give us a 1-year strategy we can afford and a dashboard the board can read in 2 minutes."

## Regulatory & framework landscape
- **NIST CSF 2.0 (Govern function):** organizational context, risk strategy, roles, policy, oversight.
- **CIS Controls v8 IG1:** an essential baseline for resource-limited organizations.
- **GDPR (EU donors) and PCI DSS (online donations)**

## Industry controls to know
- Strategy aligned to mission and business objectives
- Risk appetite statement
- RACI for security responsibilities
- KGIs, KPIs and KRIs

## Your engagement tasks
1. Write `STRATEGY.md` (1 page): mission alignment, current vs target state, 4 initiatives with cost, a risk appetite statement, and a RACI table.
2. Build `metrics.csv` with 8 monthly metrics, labeling each as KPI or KRI with a target/threshold (e.g. MFA coverage %, phishing click rate, critical patch age).
3. Write `dashboard.py` that generates `dashboard.md` with a red/amber/green status per metric and the trend vs last month.
4. Write 3 lines explaining why each metric matters **to the mission**, not to IT.

## Client deliverable
1-year security strategy and an RAG board dashboard.

## Tools
Python, Markdown

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance · D3 Information Security Program |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Strategy aligned to business objectives
- KGI vs KPI vs KRI
- Risk appetite vs tolerance; RACI

**Practice question** (my own exam-style question, not from an official question bank):

What is the MOST important factor when developing an information security strategy?

- **A.** Industry best practices
- **B.** Available budget
- **C.** Alignment with business objectives
- **D.** Latest threat intelligence

<details><summary>Answer</summary>

**C.** Strategy exists to support business goals. Everything else is an input.
</details>

## Interview talking point
"As a vCISO exercise, I wrote a mission-aligned security strategy for an NGO and built a KPI/KRI board dashboard."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
