# Lab 23: GCP Asset & IAM Review

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 23", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Signalpath AdTech |
| **Industry** | Advertising technology |
| **Environment** | GCP data platform processing cookie and device IDs for EU and California users |
| **Your role** | Privacy-focused cloud auditor |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
An EU data protection authority sent a questionnaire about who can access personal data in Signalpath's GCP data lake. Over-broad 'Editor' roles were granted for convenience years ago.

## The ask
> "Tell us who can touch personal data and whether any of it is public."

## Regulatory & framework landscape
- **GDPR Art. 5(1)(f) & Art. 32:** integrity, confidentiality and security of processing. **Art. 25:** data protection by design.
- **CCPA/CPRA:** California consumer data, including the sale/sharing of data for advertising.
- **CIS Google Cloud Platform Foundation Benchmark:** avoid primitive roles, no public buckets.

## Industry controls to know
- No primitive roles (Owner/Editor/Viewer) for humans on data projects
- No `allUsers` / `allAuthenticatedUsers` bindings
- Asset inventory as the basis for a data map

## Your engagement tasks
1. Start a **GCP free trial** (don't activate a full account), create project `lab23-<random>`, and set a budget alert.
2. Create one bucket with fake data and grant a test principal `roles/editor` at project level (a deliberate finding).
3. Export the IAM policy and Cloud Asset Inventory (`gcloud asset search-all-iam-policies`) to JSON. Write `gcp_review.py` to flag primitive roles and public bindings.
4. Write `DPA_RESPONSE.md`: a draft answer to the regulator's access question, with remediation.

## Client deliverable
IAM review findings and a draft regulator response.

## Tools
GCP Console, `gcloud`, Cloud Asset Inventory, Python

## 🚨 Teardown (do not skip)
- [ ] Delete the bucket
- [ ] Shut down the project: `gcloud projects delete lab23-<random>`
- [ ] Run `./scripts/cost-sweep.sh gcp` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 23" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D6 Legal, Risk & Compliance · D2 Cloud Data Security |

**Exam concepts to reinforce while you work:**
- GDPR controller vs processor
- Privacy by design and by default
- Data processing agreements

**Practice question** (my own exam-style question, not from an official question bank):

Under GDPR, a cloud provider processing personal data on behalf of a customer is a:

- **A.** Processor
- **B.** Data subject
- **C.** Supervisory authority
- **D.** Controller

<details><summary>Answer</summary>

**A.** The customer decides the purposes (controller). The provider processes on their behalf (processor).
</details>

## Interview talking point
"I audited GCP IAM for primitive roles and public exposure to answer a GDPR regulator inquiry for an ad-tech firm."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
