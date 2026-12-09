# Lab 10: CI Compliance Gate for SOC 2

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Helix Workflow (B2B SaaS) |
| **Industry** | B2B SaaS |
| **Environment** | 60-person startup on GitHub + AWS, entering a SOC 2 Type II observation period |
| **Your role** | GRC engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Helix's auditor will sample changes over 6 months and ask: was every production change reviewed and tested against security standards? Right now policy checks run only when someone remembers.

## The ask
> "Make the policy checks automatic on every PR, and give the auditor the evidence."

## Regulatory & framework landscape
- **SOC 2 CC8.1:** change management (authorized, tested, approved changes).
- **ISO 27001:2022 A.8.32:** change management; **A.8.25:** secure development lifecycle.
- **Type II vs Type I:** Type II proves controls *operated* over time, so CI run history becomes evidence.

## Industry controls to know
- Automated policy checks required to merge
- Branch protection with required review
- Retained run logs as evidence

## Your engagement tasks
1. Create `.github/workflows/compliance-gate.yml` running `opa test`, `conftest` (Labs 06, 07, 09) and `checkov` on every PR.
2. Open a PR that adds a non-compliant resource and confirm the workflow **fails**.
3. Fix it and confirm it **passes**.
4. Write `AUDIT_EVIDENCE.md` explaining how an auditor samples PR + workflow run links for CC8.1, and enable branch protection on `main`.

## Client deliverable
A working CI gate with a failed run, a passed run, and an evidence guide.

## Tools
GitHub Actions (free on public repos), OPA, Conftest, Checkov

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D3 IS Acquisition, Development & Implementation · D1 Information System Auditing Process |
| **CCSP** | D4 Cloud Application Security |

**Exam concepts to reinforce while you work:**
- Change management: authorize, test, approve, segregate deploy
- SOC 2 Type I (design at a point in time) vs Type II (operating effectiveness over a period)
- Automated evidence of operating effectiveness

**Practice question** (my own exam-style question, not from an official question bank):

A SOC 2 Type II report differs from a Type I report because it:

- **A.** Is intended for general public use
- **B.** Is issued only to cloud providers
- **C.** Covers privacy criteria
- **D.** Tests operating effectiveness of controls over a period

<details><summary>Answer</summary>

**D.** Type I covers design at a point in time. Type II covers how the controls operated over a period (typically 6–12 months).
</details>

## Interview talking point
"I built a CI compliance gate that enforces policy on every change and produces SOC 2 CC8.1 change-management evidence automatically."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
