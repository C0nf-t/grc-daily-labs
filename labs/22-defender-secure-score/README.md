# Lab 22: Defender for Cloud Secure Score

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 22", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Fieldstone Agricultural Co-op |
| **Industry** | Agriculture |
| **Environment** | Farmer-owned co-op with grain trading and member payments on Azure |
| **Your role** | Cyber risk advisor |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
Fieldstone's cyber insurance renewal questionnaire asks about MFA, backups and cloud security posture. Premiums jumped 40% last year, and the board wants to improve the answers before renewal.

## The ask
> "What does Azure say is wrong with our setup, and which fixes will help most with our insurance?"

## Regulatory & framework landscape
- **Cyber insurance underwriting requirements:** MFA, EDR, backups and privileged access are commonly required.
- **CIS Azure Foundations Benchmark**
- **NIST CSF 2.0 Small Business Quick Start Guides**

## Industry controls to know
- Defender for Cloud **Foundational CSPM (free)**: secure score and recommendations
- MFA for all users
- No paid Defender plans for this lab

## Your engagement tasks
1. In Defender for Cloud, confirm **all paid plans are Off** (Environment settings).
2. Review the secure score and export recommendations to CSV.
3. Write `insurance_map.py` to tag each recommendation as 'insurance-relevant' (MFA, backup, admin access, logging) and rank them.
4. Write `RENEWAL_BRIEF.md`: the top 5 fixes that improve both the secure score and the insurance answers.

## Client deliverable
Recommendations ranked by insurance impact.

## Tools
Microsoft Defender for Cloud (Foundational CSPM), Python

## 🚨 Teardown (do not skip)
- [ ] Confirm every Defender plan is **Off**
- [ ] Delete any lab resource groups
- [ ] Run `./scripts/cost-sweep.sh azure` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 22" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Risk transfer (insurance) doesn't transfer accountability
- Security metrics (secure score)
- Cyber insurance requirements

**Practice question** (my own exam-style question, not from an official question bank):

Purchasing cyber insurance is an example of:

- **A.** Risk transfer
- **B.** Risk acceptance
- **C.** Risk avoidance
- **D.** Risk mitigation

<details><summary>Answer</summary>

**A.** Financial impact is transferred, but accountability for the risk stays with the organization.
</details>

## Interview talking point
"I tied Defender for Cloud recommendations to cyber insurance requirements to cut premium risk for an agricultural co-op."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
