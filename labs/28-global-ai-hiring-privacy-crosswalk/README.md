# Lab 28: Global Privacy Crosswalk for AI Hiring

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Tessera Talent |
| **Industry** | HR tech (AI resume screening) |
| **Environment** | AI candidate-ranking tool sold to employers in the US (NYC), Canada, EU and South Africa |
| **Your role** | Privacy & AI governance consultant |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Tessera wants to expand, but each market has different rules for using personal data and AI in hiring decisions. Sales keeps promising compliance that legal hasn't confirmed.

## The ask
> "One matrix: what does each jurisdiction require of us, and where are we not ready?"

## Regulatory & framework landscape
- **GDPR (EU):** Art. 22 automated decisions, Art. 35 DPIA.
- **PIPEDA (Canada) and Québec Law 25:** consent and notice of automated decisions.
- **POPIA (South Africa):** Section 71 automated decision-making.
- **NYC Local Law 144:** bias audits and notice for automated employment decision tools.
- **EU AI Act:** employment AI is **high-risk** (Annex III). Check the current application dates, which have been subject to change.

## Industry controls to know
- Notice to candidates
- Human review / right to contest
- Bias audit
- DPIA / impact assessment
- Data retention and cross-border transfer

## Your engagement tasks
1. Build `requirements.csv`: requirement, GDPR, PIPEDA/Law 25, POPIA, NYC LL144, EU AI Act (Y/N + article).
2. Build `tessera_controls.csv` with Tessera's current state (make it realistic: some gaps).
3. Write `gap_check.py` that outputs a per-jurisdiction readiness % and missing items.
4. Write `MARKET_ENTRY_MEMO.md`: which market is safest to enter first and why.

## Client deliverable
Jurisdiction matrix, readiness score, market-entry memo.

## Tools
Python, CSV

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Identifying applicable legal requirements
- Privacy/data protection impact assessments
- Conflicting jurisdictions

**Practice question** (my own exam-style question, not from an official question bank):

When privacy laws in multiple jurisdictions conflict, the security manager should FIRST:

- **A.** Apply the strictest law everywhere
- **B.** Consult legal counsel to determine applicable requirements
- **C.** Apply the home-country law only
- **D.** Stop processing data

<details><summary>Answer</summary>

**B.** Legal interpretation belongs to counsel. Then security designs controls to meet the result.
</details>

## Interview talking point
"I built a multi-jurisdiction AI privacy crosswalk (GDPR, PIPEDA, POPIA, NYC LL144, EU AI Act) and scored readiness for market entry."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
