# Lab 11: CloudTrail Threat Hunter

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Summit Digital Asset Custody |
| **Industry** | Crypto / digital asset custody |
| **Environment** | AWS-hosted wallet infrastructure, small security team, 24/7 trading |
| **Your role** | Detection engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
A peer exchange was drained after an attacker used a stolen admin session to disable logging. Summit's board wants to know: would we even see that happening?

## The ask
> "Show me we can detect the high-risk AWS actions attackers use first."

## Regulatory & framework landscape
- **CryptoCurrency Security Standard (CCSS):** key management and security operations aspects.
- **NYDFS Part 500** (if licensed in NY): 500.6 audit trails, 500.16 incident response.
- **CIS AWS Foundations Benchmark, Section 4/5 (monitoring):** alarms on root use, console login without MFA, CloudTrail changes.

## Industry controls to know
- Root account usage
- ConsoleLogin without MFA
- `StopLogging` / `DeleteTrail` / `PutEventSelectors` (defense evasion)
- IAM policy changes and new access keys

## Your engagement tasks
1. Create `sample_cloudtrail.json` with ~15 records (copy the CloudTrail record format from AWS docs), including 4 malicious events.
2. Write `hunt.py` with one function per detection. Each returns matches with time, actor, source IP and event.
3. Output `findings.json` with severity and a CIS reference per finding.
4. Add `pytest` tests proving each detection fires on bad events and stays quiet on benign ones.

## Client deliverable
Tested hunting script and findings report.

## Tools
Python, pytest, CloudTrail log format

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience · D5 Protection of Information Assets |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- Detective controls and logging
- Protecting log integrity
- Privileged/root account monitoring

**Practice question** (my own exam-style question, not from an official question bank):

Which control BEST protects the integrity of cloud audit logs?

- **A.** Sending logs to a separate, restricted account with immutability/validation
- **B.** Encrypting logs in transit
- **C.** Reviewing logs weekly
- **D.** Retaining logs for 90 days

<details><summary>Answer</summary>

**A.** Segregated, immutable storage stops a compromised admin from altering the evidence.
</details>

## Interview talking point
"I wrote tested CloudTrail detections for root use, MFA-less logins and logging tampering, which attackers use to hide."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
