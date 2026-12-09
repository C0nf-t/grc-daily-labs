# Lab 18: S3 Posture Checker

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 18", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Pinecrest & Hale LLP |
| **Industry** | Legal services |
| **Environment** | Law firm using S3 for e-discovery document storage |
| **Your role** | Cloud security consultant |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
A Fortune 500 client sent Pinecrest its outside counsel guidelines, which require encryption, no public access and proof of it. The firm's IT manager doesn't know which buckets comply.

## The ask
> "Give us a report we can attach to our client security questionnaire."

## Regulatory & framework landscape
- **ABA Model Rule 1.6(c):** reasonable efforts to prevent unauthorized disclosure of client information.
- **Client outside counsel guidelines (OCGs):** contractual security requirements from corporate clients.
- **CIS AWS 2.1.x:** S3 encryption, public access block, MFA delete/versioning.

## Industry controls to know
- Block Public Access on all buckets
- Default encryption (SSE-S3 or SSE-KMS)
- Versioning for recoverability

## Your engagement tasks
1. Create 2 test buckets with fake documents only: one compliant (encryption, BPA, versioning), one missing versioning.
2. Write `s3_check.py` (boto3) that loops over buckets and reports encryption, public access block and versioning for each.
3. Output `s3_report.md` with ✅/❌ per bucket per control and a CIS reference.
4. Add a one-paragraph "Attestation summary" the firm could paste into a client questionnaire.

## Client deliverable
Bucket compliance report and attestation paragraph.

## Tools
Python, boto3, AWS S3

## 🚨 Teardown (do not skip)
- [ ] Empty and delete **both** test buckets (`aws s3 rb s3://<bucket> --force`)
- [ ] Run `./scripts/cost-sweep.sh aws` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 18" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D2 Cloud Data Security · D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Encryption at rest
- Data owner vs data custodian
- Contractual security obligations

**Practice question** (my own exam-style question, not from an official question bank):

Which role is responsible for implementing the encryption required by a data classification policy?

- **A.** Data subject
- **B.** Auditor
- **C.** Data owner
- **D.** Data custodian

<details><summary>Answer</summary>

**D.** The owner defines the protection. The custodian (often IT) implements and maintains it.
</details>

## Interview talking point
"I built a boto3 S3 posture checker that produced client-questionnaire evidence for a law firm bound by ABA confidentiality rules."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
