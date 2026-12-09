# Lab 06: Rego Basics: Config Guardrails

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Kestrel Mutual Insurance |
| **Industry** | Insurance |
| **Environment** | Microservices with JSON/YAML app configs, deployed by 12 product teams |
| **Your role** | Policy-as-code engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Kestrel is regulated by NYDFS. An exam found application configs with MFA disabled and logs retained for only 30 days. Today every config is reviewed by hand, and reviewers miss things.

## The ask
> "Can we write the rules once and check every config automatically?"

## Regulatory & framework landscape
- **NYDFS 23 NYCRR Part 500 (amended 2023):** 500.12 MFA, 500.6 audit trail retention, 500.15 encryption.
- **NAIC Insurance Data Security Model Law:** adopted by many states, and modeled on Part 500.
- **Open Policy Agent (OPA):** a CNCF-graduated policy engine and a common enterprise policy-as-code choice.

## Industry controls to know
- MFA required for any externally accessible service
- Audit log retention ≥ the regulatory minimum
- Encryption at rest enabled
- Environment tag present for asset inventory (500.13)

## Your engagement tasks
1. Create 3 sample configs in `input/` (one compliant, two not), e.g. `{"service":"claims-api","mfa_enabled":false,"log_retention_days":30,...}`.
2. Write `policy/kestrel.rego` with `deny` rules for each control. Every message must cite the NYDFS section.
3. Write `policy/kestrel_test.rego` and run `opa test policy/ -v` until all tests pass.
4. Run `opa eval` against each input and paste the output into your README.

## Client deliverable
Rego policy with unit tests and regulation-cited denial messages.

## Tools
OPA (`brew install opa`), Rego

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D3 IS Acquisition, Development & Implementation · D5 Protection of Information Assets |
| **CCSP** | D4 Cloud Application Security |

**Exam concepts to reinforce while you work:**
- Preventive vs detective vs corrective controls
- Policy → standard → procedure → guideline hierarchy
- Automated controls are more consistent than manual ones

**Practice question** (my own exam-style question, not from an official question bank):

Which is a PREVENTIVE control?

- **A.** An IDS alert
- **B.** A quarterly configuration audit
- **C.** Weekly log review
- **D.** A policy engine that blocks non-compliant deployments

<details><summary>Answer</summary>

**D.** It stops the violation before it happens. The others detect after the fact.
</details>

## Interview talking point
"I translated NYDFS Part 500 requirements into tested OPA policies that fail non-compliant configs with the exact regulation cited."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
