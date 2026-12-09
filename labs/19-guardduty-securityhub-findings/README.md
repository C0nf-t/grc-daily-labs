# Lab 19: GuardDuty & Security Hub Findings

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 19", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Nimbus Therapeutics |
| **Industry** | Life sciences / biotech |
| **Environment** | AWS research environment holding clinical trial data and drug-discovery IP |
| **Your role** | Cloud detection engineer |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
Nimbus is preparing for an FDA inspection and a partnership with a large pharma company, which asked how Nimbus detects threats to research data. They have no threat detection enabled.

## The ask
> "Turn on threat detection, show us what findings look like, and feed them to our SOC pipeline."

## Regulatory & framework landscape
- **FDA 21 CFR Part 11:** electronic records, audit trails and system security for GxP data.
- **GxP / data integrity (ALCOA+)**
- **NIST CSF 2.0 DE.CM:** continuous monitoring.
- Note: newer AWS consoles may call this service **Security Hub CSPM**, so follow the current console name.

## Industry controls to know
- Threat detection enabled in used regions
- Centralized findings
- Findings routed to SOC triage

## Your engagement tasks
1. Enable GuardDuty and Security Hub in **one region only** (30-day free trials).
2. Generate **sample** findings (`aws guardduty create-sample-findings` or console 'Generate sample findings'). No real attack needed.
3. Export ~5 findings to JSON and run them through your **Lab 14 normalizer**.
4. Write `FINDINGS_BRIEF.md` explaining 3 findings in business terms for a biotech (what IP or trial data is at risk). **Then do the teardown below the same day.**

## Client deliverable
Normalized real-format findings and a business brief.

## Tools
GuardDuty, Security Hub, AWS CLI, Lab 14 normalizer

## 🚨 Teardown (do not skip)
- [ ] **Disable GuardDuty:** `aws guardduty delete-detector --detector-id <id> --region <r>`
- [ ] **Disable Security Hub:** `aws securityhub disable-security-hub --region <r>`
- [ ] Both trials **bill after 30 days** if left on, so double-check every region you touched
- [ ] Run `./scripts/cost-sweep.sh aws` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 19" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- Continuous monitoring / threat detection
- Validating detections with test events
- Cost governance for cloud services

**Practice question** (my own exam-style question, not from an official question bank):

What is the BEST way to validate a newly deployed threat detection capability?

- **A.** Generate simulated/sample events and confirm alerts reach triage
- **B.** Review vendor documentation
- **C.** Ask the vendor for a certificate
- **D.** Wait for a real incident

<details><summary>Answer</summary>

**A.** Controlled test events prove the full detection-to-response path works.
</details>

## Interview talking point
"I enabled AWS threat detection, piped real-format findings through my normalizer, and translated them into data-integrity risk for a biotech."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
