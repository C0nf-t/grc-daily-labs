# Lab 20: Prowler Assessment & Full Teardown

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 20", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Sterling Ridge Wealth Partners |
| **Industry** | Wealth management / broker-dealer |
| **Environment** | Registered investment adviser with client portfolio data in AWS |
| **Your role** | Cloud security assessor |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
The SEC's amended Regulation S-P requires a written incident response program and customer breach notification. Sterling Ridge's compliance officer needs an independent cloud assessment to support the annual review.

## The ask
> "Assess our AWS account and give me a prioritized remediation plan."

## Regulatory & framework landscape
- **SEC Regulation S-P (2024 amendments):** incident response program, 30-day customer notification, service-provider oversight.
- **FINRA cybersecurity guidance**
- **CIS AWS Foundations Benchmark** (Prowler's default compliance mapping).

## Industry controls to know
- Account-level CIS checks
- Prioritization by severity × business impact
- Remediation ownership and dates

## Your engagement tasks
1. Install Prowler (`pipx install prowler`) and run `prowler aws --compliance cis_3.0_aws` (or the latest CIS version listed by `prowler aws --list-compliance`). It's read-only.
2. Write `prioritize.py` to load the output and rank FAIL findings by severity, then group them by service.
3. Produce `REMEDIATION_PLAN.md` with the top 10 fixes, owner, effort and target date.
4. **Complete the full AWS teardown below and run `cost-sweep.sh aws` until it's clean.**

## Client deliverable
Prowler results, remediation plan, clean cost sweep.

## Tools
Prowler, Python, AWS CLI

## 🚨 Teardown (do not skip)
- [ ] Work through **every** box in the AWS checklist in [COST_SAFETY.md](../../COST_SAFETY.md)
- [ ] Delete the Lab 16 CloudTrail trail and its S3 bucket (or keep exactly one free management trail)
- [ ] Delete all lab IAM access keys
- [ ] Set calendar reminders to re-check billing at +1 and +7 days
- [ ] Run `./scripts/cost-sweep.sh aws` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 20" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D1 Information System Auditing Process · D5 Protection of Information Assets |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Vulnerability assessment vs penetration test
- Prioritize by business risk, not count
- Remediation plans with owners and dates

**Practice question** (my own exam-style question, not from an official question bank):

Assessment findings should PRIMARILY be prioritized by:

- **A.** Number of affected resources
- **B.** CVSS score alone
- **C.** Risk to the business (likelihood and impact)
- **D.** Ease of remediation

<details><summary>Answer</summary>

**C.** Risk-based prioritization considers business impact. CVSS and effort are inputs, not the deciding factor.
</details>

## Interview talking point
"I ran a CIS assessment with Prowler for a wealth manager under SEC Reg S-P and delivered a prioritized remediation plan."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
