# Lab 03: Leaked Cloud Key Response

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Pixelforge Games |
| **Industry** | Gaming / digital media startup |
| **Environment** | 40 engineers, AWS-hosted multiplayer backend, public GitHub org for mods/SDKs |
| **Your role** | Incident response advisor |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
A community member emailed Pixelforge: an AWS access key is sitting in a commit in one of their public SDK repos. The engineering lead's first instinct is to delete the repo. Pixelforge is going through SOC 2 Type I, and the auditor will ask how this was handled.

## The ask
> "What do we do in the next 15 minutes, and how do we make sure this never happens again?"

## Regulatory & framework landscape
- **NIST SP 800-61 Rev. 3 (2025):** incident response, now organized around CSF 2.0 functions.
- **SOC 2 CC7.3–CC7.5:** evaluating, responding to and recovering from incidents.
- **CIS Controls v8, Control 3 (Data Protection) and 16 (Application Software Security)**
- **AWS Shared Responsibility Model:** credential hygiene is the customer's job.

## Industry controls to know
- Containment first: **disable the key**, then investigate (deleting the repo destroys evidence and doesn't revoke the key)
- Review CloudTrail for every API call made with that access key ID
- Secret scanning in pre-commit **and** CI (defense in depth)
- Short-lived credentials (SSO / OIDC) instead of long-lived keys

## Your engagement tasks
1. Create a throwaway local repo and commit a **fake** key using AWS's documented example format (`AKIAIOSFODNN7EXAMPLE`). Never use a real one.
2. Install `gitleaks` (free) and run `gitleaks detect` to catch it in history.
3. Add a `pre-commit` hook running gitleaks, then show that a second fake-key commit is **blocked**.
4. Write `PLAYBOOK.md`: a 1-page leaked-credential runbook with ordered steps (disable, scope via CloudTrail, rotate, purge history, notify, lessons learned), each mapped to an 800-61r3 / CSF 2.0 function.

## Client deliverable
`PLAYBOOK.md` plus a screenshot of the blocked commit.

## Tools
gitleaks, pre-commit, git, CloudTrail (concepts only)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- IR lifecycle: prepare, detect/analyze, contain, eradicate, recover, lessons learned
- Containment before eradication
- Evidence preservation and chain of custody

**Practice question** (my own exam-style question, not from an official question bank):

A cloud access key is discovered in a public code repository. What is the FIRST action?

- **A.** Revoke/disable the key
- **B.** Review the audit logs for its use
- **C.** Notify regulators
- **D.** Delete the repository

<details><summary>Answer</summary>

**A.** Contain first: deleting the repo doesn't revoke the key and destroys evidence. Log review comes right after containment.
</details>

## Interview talking point
"I wrote a leaked-key runbook built on 'contain first' and showed preventive controls with gitleaks pre-commit hooks."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
