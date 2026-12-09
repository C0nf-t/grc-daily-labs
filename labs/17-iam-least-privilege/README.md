# Lab 17: IAM Least Privilege Review

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 17", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Vantage Streaming |
| **Industry** | Media & entertainment |
| **Environment** | Video streaming platform, 15 AWS IAM roles, contractors with broad access |
| **Your role** | Identity & access consultant |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
A contractor's laptop was stolen. Their IAM policy turned out to grant `s3:*` on `*`, including the bucket of unreleased content. A leak of an unreleased show would cost millions.

## The ask
> "Show us how bad our policies are and give us least-privilege replacements."

## Regulatory & framework landscape
- **SOC 2 CC6.1 / CC6.3:** logical access and role-based access.
- **ISO 27001:2022 A.5.15 (access control), A.8.2 (privileged access)**
- **MPA / TPN content security best practices:** the film and TV industry's vendor security program for pre-release content.

## Industry controls to know
- No wildcard actions/resources on sensitive data
- Separate read vs. write roles
- Periodic access reviews

## Your engagement tasks
1. Write 3 deliberately over-permissive policies in `bad/` (`s3:*`, `iam:*`, `Resource: *`).
2. Run `aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://bad/x.json` on each. This API is free and creates nothing.
3. Write least-privilege versions in `good/` scoped to a named bucket prefix, and validate them to zero security warnings.
4. Write `ACCESS_REVIEW.md` with a before/after table and the business risk of each.

## Client deliverable
Before/after policies with Access Analyzer findings.

## Tools
AWS CLI, IAM Access Analyzer `validate-policy`

## 🚨 Teardown (do not skip)
- [ ] Delete any IAM users/roles/policies you created in the console (validation alone creates nothing)
- [ ] Delete any access keys created for the CLI, or use `aws configure sso` instead
- [ ] Run `./scripts/cost-sweep.sh aws` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 17" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D3 Cloud Platform & Infrastructure Security · D4 Cloud Application Security |

**Exam concepts to reinforce while you work:**
- Least privilege and need to know
- Periodic access reviews
- Data owner approves access; custodian implements

**Practice question** (my own exam-style question, not from an official question bank):

Who should approve access to a sensitive data set?

- **A.** The help desk
- **B.** The system administrator
- **C.** The security manager
- **D.** The data owner

<details><summary>Answer</summary>

**D.** The data owner is accountable for the data and decides who gets access. IT only implements it.
</details>

## Interview talking point
"I used IAM Access Analyzer to show over-privileged policies were risky and rewrote them to least privilege for a media company protecting pre-release content."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
