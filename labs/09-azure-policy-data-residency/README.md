# Lab 09: Azure Policy as Code: Data Residency

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Maple Ridge Municipal Services |
| **Industry** | Public sector (Canadian municipality) |
| **Environment** | Moving citizen services to Azure. Residents' data must stay in Canada. |
| **Your role** | Cloud governance consultant |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Council approved a move to Azure on one condition: resident data never leaves Canada. A pilot team already deployed a test storage account in East US. The city also runs some AWS workloads and wants the same rule there.

## The ask
> "Make it impossible to deploy outside Canadian regions, on both clouds."

## Regulatory & framework landscape
- **Provincial privacy law (e.g. Ontario MFIPPA) and municipal data-residency commitments**
- **Canadian Centre for Cyber Security ITSG-33:** the security control catalogue for Canadian government (based on NIST 800-53).
- **Azure Policy:** native deny-at-deployment guardrails, free to use.
- **NIST 800-53 SA-9(5):** processing, storage and service location.

## Industry controls to know
- Allowed locations: `canadacentral`, `canadaeast` only
- Required tags: `data_owner`, `classification`
- Deny public network access on storage

## Your engagement tasks
1. Write `azure/allowed-locations.json`, a custom Azure Policy definition with `if`/`then` `deny` logic (validate the JSON structure locally).
2. Write `rego/residency.rego`, which enforces the same rule for AWS Terraform (`ca-central-1`, `ca-west-1`).
3. Test the Rego with Conftest against compliant and non-compliant sample `.tf` files.
4. Write `COMPARISON.md`: a table comparing native cloud policy vs. OPA (where each is enforced, pros/cons, when to use which).

## Client deliverable
Equivalent residency guardrails for Azure and AWS, plus a comparison table.

## Tools
Azure Policy JSON, Conftest, Rego

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D6 Legal, Risk & Compliance · D2 Cloud Data Security |

**Exam concepts to reinforce while you work:**
- Data sovereignty, residency and localization
- Jurisdiction follows data location
- Cloud region selection as a legal control

**Practice question** (my own exam-style question, not from an official question bank):

What is the PRIMARY legal concern of storing citizens' data in a foreign cloud region?

- **A.** Reduced availability
- **B.** Higher latency
- **C.** The data may be subject to foreign laws and legal access
- **D.** Higher storage costs

<details><summary>Answer</summary>

**C.** Data stored in another jurisdiction can be compelled under that jurisdiction's laws (sovereignty).
</details>

## Interview talking point
"I implemented data-residency guardrails for Canadian public sector in both Azure Policy and OPA, and can explain when to use native vs. third-party policy engines."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
