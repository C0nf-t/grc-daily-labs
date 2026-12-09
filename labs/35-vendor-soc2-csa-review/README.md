# Lab 35: Cloud Vendor Assurance Review (SOC 2 + CSA STAR)

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Bayside General Hospital |
| **Industry** | Hospital system |
| **Environment** | Evaluating a cloud patient-scheduling SaaS that will store PHI |
| **Your role** | Third-party risk analyst |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Bayside's procurement team wants to sign a cloud scheduling vendor this month. The vendor sent a SOC 2 Type II report and points to its CSA STAR listing. Nobody at Bayside knows what to look for in either.

## The ask
> "Is this vendor's assurance good enough, and what do *we* still have to do?"

## Regulatory & framework landscape
- **HIPAA:** business associate agreement required before any PHI is shared.
- **SOC 2 Type II:** scope, period, exceptions, carve-outs, CUECs.
- **CSA Cloud Controls Matrix (CCM v4) and CAIQ:** free cloud-specific control framework and questionnaire. **CSA STAR Registry:** public vendor self-assessments.
- **HITRUST:** a common healthcare assurance alternative.

## Industry controls to know
- Review report scope vs. services you'll use
- Exceptions and management responses
- Complementary User Entity Controls (CUECs) you must operate
- Subservice orgs (carve-out vs inclusive), bridge letter for gap periods

## Your engagement tasks
1. Download any vendor's **public CAIQ** from the CSA STAR Registry (free) and pick 15 questions in the IAM, encryption and logging domains.
2. Build `soc2_review.csv` using a realistic fictional SOC 2 summary (period, scope, 2 exceptions, 3 CUECs, AWS carved out).
3. Write `vendor_score.py` that scores the CAIQ answers and SOC 2 review into a risk tier (Low/Med/High) with reasons.
4. Write `VENDOR_MEMO.md`: approve / approve with conditions / reject, the CUECs Bayside must own, and the contract clauses needed (BAA, right to audit, breach notice).

## Client deliverable
Vendor risk tier and procurement memo.

## Tools
CSA STAR Registry, CCM/CAIQ (free), Python

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D1 Information System Auditing Process · D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- Complementary User Entity Controls (CUECs)
- Carve-out vs inclusive subservice orgs; bridge letters
- CSA STAR / CCM / CAIQ

**Practice question** (my own exam-style question, not from an official question bank):

Controls in a vendor's SOC 2 report that the CUSTOMER must implement are called:

- **A.** Complementary User Entity Controls
- **B.** Subservice controls
- **C.** Carve-out controls
- **D.** Compensating controls

<details><summary>Answer</summary>

**A.** CUECs are your side of the deal. The vendor's controls assume you operate them.
</details>

## Interview talking point
"I reviewed a cloud vendor's SOC 2 Type II and CSA CAIQ for a hospital, identified CUECs and carve-outs, and wrote the approval conditions."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
