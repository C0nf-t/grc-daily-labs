# Lab 07: Terraform Guardrails for PCI

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Meridian Pay |
| **Industry** | Fintech / payment processing |
| **Environment** | AWS, all infrastructure in Terraform, cardholder data environment (CDE) in a dedicated account |
| **Your role** | Cloud compliance engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Meridian's QSA flagged that an engineer briefly created an unencrypted S3 bucket and a security group open to 0.0.0.0/0 inside the CDE. Nothing was breached, but PCI DSS v4.0.1 expects preventive controls, not just detection.

## The ask
> "Stop non-compliant infrastructure before it is ever deployed."

## Regulatory & framework landscape
- **PCI DSS v4.0.1:** Req 1.3 (restrict CDE network access), Req 3.5 (protect stored account data), Req 6.5 (change management). The future-dated requirements became mandatory 31 Mar 2025.
- **CIS AWS Foundations Benchmark:** S3 encryption and security group controls.
- **Shift-left security:** catching misconfiguration at plan time is far cheaper than fixing it in production.

## Industry controls to know
- No security group ingress from 0.0.0.0/0 on admin or DB ports
- S3 server-side encryption + Block Public Access
- Required `data_classification` tag on CDE resources

## Your engagement tasks
1. Write `main.tf` with 2 compliant and 2 non-compliant resources (**do not apply**; no AWS account needed).
2. Write Conftest policies in `policy/` that parse the HCL directly (`conftest test main.tf --parser hcl2`).
3. Each denial cites the PCI DSS requirement number.
4. Fix the bad resources, re-run, and show the clean pass.

## Client deliverable
Conftest policies with before/after output.

## Tools
Terraform (HCL, no apply), Conftest, Rego

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D3 IS Acquisition, Development & Implementation |
| **CCSP** | D3 Cloud Platform & Infrastructure Security · D4 Cloud Application Security |

**Exam concepts to reinforce while you work:**
- Shift-left / security in the SDLC
- Infrastructure as code and configuration baselines
- Defects cost more to fix the later they're found

**Practice question** (my own exam-style question, not from an official question bank):

What is the GREATEST benefit of scanning infrastructure-as-code templates before deployment?

- **A.** Misconfigurations are prevented from reaching production at lower cost
- **B.** It satisfies all PCI DSS requirements
- **C.** It removes the need for change management
- **D.** It eliminates the need for runtime monitoring

<details><summary>Answer</summary>

**A.** Early detection is cheapest, but it complements rather than replaces monitoring and change control.
</details>

## Interview talking point
"I built preventive PCI DSS v4.0.1 guardrails that block non-compliant Terraform before deployment."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
