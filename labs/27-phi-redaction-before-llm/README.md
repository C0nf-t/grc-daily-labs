# Lab 27: PHI Redaction Before the LLM

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | CareLine Virtual Health |
| **Industry** | Telehealth |
| **Environment** | Patient chat triage using a third-party LLM API |
| **Your role** | AI security engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
CareLine's legal team won't approve sending raw patient chat to an LLM vendor. They want identifiers stripped first, following HIPAA's minimum-necessary standard and the de-identification Safe Harbor method.

## The ask
> "Strip patient identifiers before anything leaves our environment, and prove it works."

## Regulatory & framework landscape
- **HIPAA minimum necessary standard (164.502(b))**
- **HIPAA de-identification, Safe Harbor (164.514(b)(2)):** 18 identifier types.
- **OWASP Top 10 for LLMs, LLM02 Sensitive Information Disclosure**

## Industry controls to know
- Pre-processing redaction layer
- Test suite for redaction accuracy
- Logging of redaction events (without logging the PHI itself)

## Your engagement tasks
1. Install Microsoft Presidio locally (`pip install presidio-analyzer presidio-anonymizer`, plus a spaCy model).
2. Write `redact.py` that replaces names, dates, phone numbers, emails, addresses and an MRN pattern (custom recognizer) with tokens.
3. Write `test_redact.py` with 10 fake patient messages and assertions that no identifiers survive.
4. Document which of the 18 Safe Harbor identifiers you cover and which you don't (being honest about gaps is the point).

## Client deliverable
Redaction module, tests, and a Safe Harbor coverage table.

## Tools
Microsoft Presidio, spaCy, pytest

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D2 Cloud Data Security |

**Exam concepts to reinforce while you work:**
- Masking, tokenization, anonymization vs pseudonymization
- De-identification methods
- Minimum necessary / data minimization

**Practice question** (my own exam-style question, not from an official question bank):

Replacing identifiers with tokens that can be reversed using a separately stored mapping is:

- **A.** Pseudonymization
- **B.** Hashing
- **C.** Encryption at rest
- **D.** Anonymization

<details><summary>Answer</summary>

**A.** Pseudonymized data can be re-identified with the key, so it's still personal data under GDPR. Anonymized data can't be.
</details>

## Interview talking point
"I built and tested a PHI redaction layer with Presidio so patient data meets HIPAA minimum necessary before reaching an LLM."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
