# Lab 08: Multi-Cloud IaC Due Diligence

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Trailhead Outdoor Retail |
| **Industry** | Retail / e-commerce (M&A) |
| **Environment** | Trailhead (AWS) is acquiring a DTC brand on Azure, and their data platform is on GCP |
| **Your role** | M&A security due-diligence analyst |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Trailhead is acquiring a smaller retailer. Before signing, the CISO wants a fast read on the target's cloud security posture from their Terraform repos. The deal team needs findings in business terms within a day.

## The ask
> "How risky is their cloud, and what will it cost us to fix after close?"

## Regulatory & framework landscape
- **CIS Benchmarks for AWS, Azure and GCP**
- **PCI DSS v4.0.1:** both companies take card payments online.
- **M&A cyber due diligence:** findings feed deal terms, integration plans and sometimes price.

## Industry controls to know
- Public storage / buckets
- Unencrypted databases
- Overly permissive IAM / role assignments
- Logging disabled

## Your engagement tasks
1. Gather small sample Terraform for all 3 clouds (e.g. from the deliberately vulnerable `bridgecrewio/terragoat` repo, cloned **without** deploying).
2. Run `checkov -d .` and `trivy config .` and save JSON output for each.
3. Write `compare.py` to merge findings into one table: cloud, resource, issue, CIS ref, which tools caught it.
4. Write a 5-bullet `DILIGENCE_MEMO.md`: top risks, rough remediation effort (S/M/L), and a deal recommendation.

## Client deliverable
Merged findings table and a one-page diligence memo.

## Tools
Checkov, Trivy, Python, TerraGoat (read-only)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D3 IS Acquisition, Development & Implementation |
| **CCSP** | D1 Cloud Concepts, Architecture & Design · D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Due diligence (investigate) vs due care (act)
- Security in mergers & acquisitions
- Multi-cloud risk and inconsistency

**Practice question** (my own exam-style question, not from an official question bank):

Assessing a target company's security posture before acquisition is an example of:

- **A.** Due care
- **B.** Due diligence
- **C.** Risk transfer
- **D.** Residual risk acceptance

<details><summary>Answer</summary>

**B.** Due diligence is investigating to understand risk. Due care is acting responsibly on what you know.
</details>

## Interview talking point
"I ran a multi-cloud IaC security assessment for an M&A scenario and turned scanner output into a deal-ready risk memo."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
