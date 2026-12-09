# Lab 37: Business Impact Analysis (RTO/RPO)

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Seaport Container Lines |
| **Industry** | Maritime shipping |
| **Environment** | Vessel booking platform, terminal operating system, crew systems, email. Mix of on-prem and cloud. |
| **Your role** | Business continuity consultant |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
After a major shipping company was crippled by NotPetya in 2017, Seaport's insurer and regulators expect a documented BIA. Every department claims its systems are 'critical' and need zero downtime.

## The ask
> "Tell us objectively which systems must come back first and how fast."

## Regulatory & framework landscape
- **ISO 22301:** business continuity management systems.
- **NIST SP 800-34 Rev. 1:** contingency planning, including the BIA template.
- **IMO Resolution MSC.428(98):** cyber risk must be addressed in ships' safety management systems.

## Industry controls to know
- MTD (maximum tolerable downtime)
- RTO ≤ MTD − WRT (work recovery time)
- RPO driving backup frequency
- Dependency mapping (a system can't recover before what it depends on)

## Your engagement tasks
1. Build `bia.csv` for 10 processes: financial/operational/regulatory/reputational impact at 4h, 24h, 72h and 1 week, plus dependencies.
2. Write `bia.py` that derives MTD from when impact becomes unacceptable, assigns RTO/RPO tiers, and orders recovery so dependencies come first.
3. Flag any process whose stated RTO is shorter than a dependency's RTO (a common BIA error).
4. Write `BIA_SUMMARY.md` with a recovery tier table and 3 recommendations for leadership sign-off.

## Client deliverable
BIA with tiered RTO/RPO and dependency-ordered recovery sequence.

## Tools
Python, CSV

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience |
| **CCSP** | D3 Cloud Platform & Infrastructure Security · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- BIA is the first step in BCP
- MTD, RTO, RPO, WRT relationships
- Dependency mapping

**Practice question** (my own exam-style question, not from an official question bank):

The recovery point objective (RPO) PRIMARILY determines:

- **A.** The order of recovery
- **B.** How fast systems must be restored
- **C.** The maximum acceptable data loss and therefore backup frequency
- **D.** The location of the DR site

<details><summary>Answer</summary>

**C.** RPO is about data (how far back you can lose). RTO is about time to restore.
</details>

## Interview talking point
"I ran a BIA for a shipping line, deriving MTD/RTO/RPO tiers and a dependency-aware recovery order aligned to ISO 22301 and NIST 800-34."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
