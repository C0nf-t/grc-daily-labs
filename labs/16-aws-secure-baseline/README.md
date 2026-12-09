# Lab 16: Secure AWS Account Baseline

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 16", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | BrightPath Learning |
| **Industry** | EdTech (K-12) |
| **Environment** | Brand-new AWS account for a student-reading app |
| **Your role** | Cloud security consultant |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
BrightPath is about to sign its first school districts. The districts' contracts require FERPA and student-privacy protections, and the founders created the AWS account last week using root for everything.

## The ask
> "Lock down the account properly before any student data goes in."

## Regulatory & framework landscape
- **FERPA:** student education records. **COPPA:** children under 13. **State student privacy laws** (many districts require signed data privacy agreements).
- **CIS AWS Foundations Benchmark, Section 1 (IAM) and Section 3/4 (logging)**
- **AWS Well-Architected, Security Pillar**

## Industry controls to know
- Root MFA and no root access keys (CIS 1.4–1.5)
- Budget alerts (cost governance)
- Admin via IAM Identity Center or an MFA'd admin user, not root
- One multi-region CloudTrail trail (CIS 3.1)

## Your engagement tasks
1. Sign up using the **Free plan**, then enable root MFA.
2. Create AWS Budgets alerts at **$0.01 and $1**.
3. Create an admin identity with MFA and stop using root.
4. Create one multi-region CloudTrail trail (management events only). Screenshot each step into a `BASELINE.md` checklist mapped to CIS IDs.

## Client deliverable
`BASELINE.md`, an evidence-backed account baseline checklist.

## Tools
AWS Console, AWS Budgets, IAM, CloudTrail

## 🚨 Teardown (do not skip)
- [ ] **Keep** root MFA, budget alerts and the admin identity (they're free and protect you for the rest of the sprint)
- [ ] Note the CloudTrail trail + bucket name in the Lab 20 teardown list
- [ ] Run `./scripts/cost-sweep.sh aws` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 16" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D3 Cloud Platform & Infrastructure Security · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- Shared responsibility model by service model (IaaS/PaaS/SaaS)
- Management plane protection
- Privileged/root account controls

**Practice question** (my own exam-style question, not from an official question bank):

In an IaaS model, who is responsible for patching the guest operating system?

- **A.** The cloud provider
- **B.** The customer
- **C.** Shared equally
- **D.** The hypervisor vendor

<details><summary>Answer</summary>

**B.** In IaaS the customer owns the OS and above. The provider secures the physical, network and hypervisor layers.
</details>

## Interview talking point
"I baselined a new AWS account against CIS for an EdTech handling student data under FERPA/COPPA."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
