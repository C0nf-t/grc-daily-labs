# Lab 36: Quantitative Risk: ALE & Monte Carlo

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Cascade Fresh Distributors |
| **Industry** | Food & beverage distribution |
| **Environment** | Cold-chain warehouses with warehouse management system (WMS) and refrigeration controls on the network |
| **Your role** | Risk manager |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
A peer distributor lost a week of operations to ransomware and threw out $3M of spoiled inventory. Cascade's CFO will fund a $250K immutable-backup and segmentation project only if the numbers justify it.

## The ask
> "Put the risk in dollars. Is the $250K worth it?"

## Regulatory & framework landscape
- **FAIR (Factor Analysis of Information Risk):** the Open Group standard for quantitative cyber risk.
- **Classic quantitative risk formulas** (on CISM/CISA/CCSP exams): SLE = AV × EF, ALE = SLE × ARO.
- **Cyber insurance:** retention/deductible affects the residual loss.

## Industry controls to know
- Annualized loss expectancy before/after control
- Return on security investment (ROSI)
- Ranges instead of single-point guesses (Monte Carlo)

## Your engagement tasks
1. In `ale.py`, compute SLE, ALE before and after the control, and ROSI = (ALE_before − ALE_after − control_cost) / control_cost.
2. Add a Monte Carlo simulation (standard-library `random.triangular`, 10,000 runs) for loss magnitude and frequency, and output the 10th/50th/90th percentile annual loss.
3. Print a simple text histogram or loss-exceedance table.
4. Write `CFO_BRIEF.md`: a fund/don't-fund recommendation with the numbers and the key assumptions.

## Client deliverable
Quantified business case with ALE, ROSI and loss ranges.

## Tools
Python (random, statistics)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- SLE = AV × EF; ALE = SLE × ARO
- ROSI and cost-benefit analysis
- Quantitative vs qualitative risk

**Practice question** (my own exam-style question, not from an official question bank):

An asset is worth $500,000, exposure factor is 40%, and ARO is 0.5. What is the ALE?

- **A.** $100,000
- **B.** $200,000
- **C.** $250,000
- **D.** $400,000

<details><summary>Answer</summary>

**A.** SLE = 500,000 × 0.4 = $200,000; ALE = 200,000 × 0.5 = $100,000. A control costing more than the ALE reduction isn't justified.
</details>

## Interview talking point
"I quantified ransomware risk for a food distributor with ALE and a FAIR-style Monte Carlo simulation to justify a $250K control investment."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
