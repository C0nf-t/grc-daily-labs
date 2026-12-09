# Lab 44: AppSec Pipeline: STRIDE, SAST & SCA

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Gigly |
| **Industry** | Gig economy marketplace |
| **Environment** | Python API connecting customers with gig workers. Handles payouts and worker IDs. |
| **Your role** | Application security engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Gigly ships 30 times a day with no security testing. A researcher reported that one worker could view another's payout details by changing an ID in the URL. The CTO wants security in the pipeline without slowing releases.

## The ask
> "Find what's broken in our code and dependencies, and show us how to catch it before release."

## Regulatory & framework landscape
- **OWASP API Security Top 10 (2023):** API1 Broken Object Level Authorization.
- **OWASP ASVS:** verification requirements for application security.
- **PCI DSS v4.0.1 Req 6:** secure software development.
- **STRIDE:** Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.

## Industry controls to know
- Threat modeling at design time
- SAST (code) vs DAST (running app) vs SCA (dependencies)
- Object-level authorization checks
- Security gates in CI

## Your engagement tasks
1. Write a ~60-line vulnerable Flask `app.py` with an IDOR on `/payouts/<id>`, a SQL query built with string formatting, a hard-coded secret, and an old pinned dependency in `requirements.txt`.
2. Run `semgrep --config auto .` (SAST) and `pip-audit -r requirements.txt` (SCA) and save the results.
3. Write `STRIDE.md`: a table of threats per STRIDE category for the payouts API with mitigations. Note which ones SAST **can't** find (the IDOR usually needs authorization logic review or DAST).
4. Fix the code (parameterized query, ownership check, secret from env, upgraded dependency), re-scan, and show the difference.

## Client deliverable
STRIDE threat model with before/after SAST and SCA results.

## Tools
Semgrep, pip-audit, Flask (local only)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D3 IS Acquisition, Development & Implementation |
| **CCSP** | D4 Cloud Application Security |

**Exam concepts to reinforce while you work:**
- SAST (white-box, no execution) vs DAST (black-box, running) vs SCA
- STRIDE threat modeling
- Authorization flaws need logic review/DAST

**Practice question** (my own exam-style question, not from an official question bank):

Which testing technique analyzes source code WITHOUT executing the application?

- **A.** DAST
- **B.** SAST
- **C.** Fuzzing
- **D.** Penetration testing

<details><summary>Answer</summary>

**B.** SAST is static code analysis. DAST tests the running app from outside.
</details>

## Interview talking point
"I threat-modeled an API with STRIDE, ran SAST and SCA, fixed an IDOR and SQL injection, and showed which flaws each testing type can and can't catch."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
