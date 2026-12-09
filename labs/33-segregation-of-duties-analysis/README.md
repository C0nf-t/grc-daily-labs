# Lab 33: Segregation of Duties Analysis

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Ledgerly Payroll Services |
| **Industry** | Payroll / HR outsourcing |
| **Environment** | Payroll SaaS for 3,000 small businesses. Issues a SOC 1 report to customers' auditors. |
| **Your role** | IT auditor |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Ledgerly's SOC 1 auditor flagged that some staff can both add employees to payroll and approve payroll runs, a classic setup for paying ghost employees. Ledgerly is small, so full separation isn't always possible.

## The ask
> "Find every conflict, and where we can't separate duties, tell us what compensates."

## Regulatory & framework landscape
- **SOC 1 (SSAE 18):** controls relevant to customers' financial reporting (vs. SOC 2 for security).
- **COSO Internal Control framework:** segregation of duties as a control activity.
- **SOX** for Ledgerly's public-company customers relying on the SOC 1.

## Industry controls to know
- SoD conflict matrix (create vendor/employee vs approve payment)
- Compensating controls (independent review of reports/logs)
- Periodic user access recertification

## Your engagement tasks
1. Write `roles.csv` (user to permissions for 20 users) and `sod_rules.csv` (10 conflicting permission pairs: e.g. `create_employee` + `approve_payroll`, `change_bank_details` + `release_payment`).
2. Write `sod_check.py` that lists every user conflict with its rule and risk description.
3. For each conflict, recommend **remove** or **compensating control** in `SOD_REPORT.md`.
4. Add a short section explaining SOC 1 vs SOC 2 vs SOC 3 and which one Ledgerly's customers need.

## Client deliverable
SoD conflict report with remediation and compensating controls.

## Tools
Python, CSV

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D2 Governance & Management of IT · D5 Protection of Information Assets |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Segregation of duties
- Compensating controls when SoD isn't feasible
- SOC 1 vs SOC 2 vs SOC 3

**Practice question** (my own exam-style question, not from an official question bank):

In a small organization where one person must perform conflicting duties, the BEST compensating control is:

- **A.** Annual policy acknowledgment
- **B.** Additional training for that person
- **C.** Independent supervisory review of transactions/activity logs
- **D.** Requiring a stronger password

<details><summary>Answer</summary>

**C.** Independent review detects misuse that segregation would have prevented.
</details>

## Interview talking point
"I built an automated segregation-of-duties conflict analysis for a payroll provider's SOC 1 and designed compensating controls where separation wasn't feasible."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
