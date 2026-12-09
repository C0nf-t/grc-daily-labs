# Lab 15: Centralized Logging Architecture

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Aurora Mobile Telecom |
| **Industry** | Telecommunications |
| **Environment** | Regional mobile carrier with workloads in AWS, Azure and GCP after acquisitions |
| **Your role** | Security architect |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
During a customer-data inquiry, Aurora couldn't answer who accessed which subscriber records, because logs were scattered, short-retained and partly disabled.

## The ask
> "Design how we log everything to one place, and write the standard that makes teams do it."

## Regulatory & framework landscape
- **FCC CPNI rules:** protect customer proprietary network information and notify on breaches.
- **NIST SP 800-92:** log management guidance; **NIST 800-53 AU family.**
- **OMB M-21-31 logging maturity model:** a widely referenced public logging maturity tier model.

## Industry controls to know
- Log sources defined per cloud (CloudTrail, Azure Activity/Entra logs, GCP Cloud Audit Logs)
- Immutable central storage
- Retention tiers (hot vs. archive)
- Time synchronization

## Your engagement tasks
1. Draw the architecture in **Mermaid** inside `README.md` (renders on GitHub for free): sources in 3 clouds feed a central log archive, then a SIEM, then the SOC.
2. Write `LOGGING_STANDARD.md`: purpose, scope, required sources per cloud, retention, integrity protection, access, review frequency. Map each section to an AU control.
3. Add a table of required log sources by cloud, with a native service name for each.
4. Note how the design would let Aurora answer the CPNI question.

## Client deliverable
Architecture diagram and a logging standard policy.

## Tools
Mermaid, Markdown

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D4 IS Operations & Business Resilience · D5 Protection of Information Assets |
| **CCSP** | D3 Cloud Platform & Infrastructure Security · D5 Cloud Security Operations · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- Centralized logging and retention
- Time synchronization
- Policy (what/why) vs standard (specific mandatory rules)

**Practice question** (my own exam-style question, not from an official question bank):

Why is time synchronization across systems important for logging?

- **A.** It enables accurate correlation of events and supports evidential value
- **B.** It encrypts logs
- **C.** It is required for log compression
- **D.** It reduces storage costs

<details><summary>Answer</summary>

**A.** Without synced clocks you can't reconstruct an incident timeline or defend evidence.
</details>

## Interview talking point
"I designed a centralized multi-cloud logging architecture and wrote the logging standard mapped to NIST AU controls."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
