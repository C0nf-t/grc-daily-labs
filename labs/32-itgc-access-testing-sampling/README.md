# Lab 32: ITGC Testing: Terminated User Access

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Crescent Mortgage Lending |
| **Industry** | Mortgage lending |
| **Environment** | Publicly traded lender, Active Directory + loan origination system, 900 employees, high turnover |
| **Your role** | IT auditor (SOX ITGC) |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
External auditors are testing Crescent's IT general controls for SOX. The control states that terminated employees' access is removed within 1 business day. HR and IT have never reconciled their lists.

## The ask
> "Test the control the way the external auditor will, and tell us if it would pass."

## Regulatory & framework landscape
- **SOX Section 404 / PCAOB AS 2201:** ITGCs supporting financial reporting.
- **FTC GLBA Safeguards Rule (amended):** access controls, and breach notification to the FTC for events affecting 500+ consumers.
- **ISACA ITAF / audit sampling guidance**

## Industry controls to know
- Timely deprovisioning (ITGC: logical access)
- HR-to-IT reconciliation
- Sample-based testing of operating effectiveness

## Your engagement tasks
1. Write `make_data.py` that generates a fake `hr_terminations.csv` (120 rows) and `ad_users.csv` (disable dates), with ~6 deliberate exceptions. Use `random.seed(42)` so results reproduce.
2. Write `test_control.py` that draws a **random sample of 25** (record the seed: auditors must be able to re-perform), tests each for disable ≤ 1 business day, and also runs a **100% population test** for comparison.
3. Produce `WORKPAPER.md`: control description, population, sample method, attributes tested, exceptions, conclusion (effective / not effective).
4. Note in the workpaper what the sample missed that the full-population test caught. That's why data analytics is changing audit.

## Client deliverable
Audit workpaper with sample selection, exceptions and conclusion.

## Tools
Python (csv, random, datetime)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D1 Information System Auditing Process · D5 Protection of Information Assets |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Compliance (tests of controls) vs substantive testing
- Statistical vs judgmental sampling
- Re-performance and reproducibility

**Practice question** (my own exam-style question, not from an official question bank):

Testing whether terminated employees' access was removed on time is an example of:

- **A.** Substantive testing
- **B.** Compliance testing
- **C.** Penetration testing
- **D.** Vulnerability scanning

<details><summary>Answer</summary>

**B.** Compliance testing checks whether a control operates. Substantive testing checks the accuracy of data or transactions.
</details>

## Interview talking point
"I tested a SOX ITGC for terminated-user access using reproducible random sampling and a full-population analysis, and documented it in an audit workpaper."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
