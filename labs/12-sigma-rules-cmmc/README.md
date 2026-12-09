# Lab 12: Portable Detections with Sigma

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Ironclad Precision Machining |
| **Industry** | Manufacturing / defense industrial base |
| **Environment** | DoD subcontractor, AWS GovCloud for CUI, Microsoft Sentinel being evaluated |
| **Your role** | Detection engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Ironclad needs CMMC Level 2 to keep its DoD contracts. Its SIEM choice isn't final (Splunk or Sentinel), and leadership doesn't want to rewrite detections if they switch.

## The ask
> "Write detections once that work in whichever SIEM we pick."

## Regulatory & framework landscape
- **CMMC 2.0 Level 2 = NIST SP 800-171 (110 requirements):** 3.3.x audit & accountability, 3.14.6–3.14.7 monitoring for attacks.
- **DFARS 252.204-7012:** report cyber incidents to DoD within 72 hours.
- **Sigma:** an open, vendor-neutral detection rule format.

## Industry controls to know
- Audit log review and alerting (3.3.5)
- Detect unauthorized use (3.14.7)
- Protect audit logs from tampering (3.3.8)

## Your engagement tasks
1. Convert Lab 11's 4 detections into Sigma YAML rules in `rules/` (use the `aws` / `cloudtrail` logsource).
2. Include `tags:` with ATT&CK technique IDs and a custom `cmmc` reference in each rule's description.
3. Install `sigma-cli` (`pipx install sigma-cli`) and validate the rules.
4. Convert them to two backends (e.g. Splunk and KQL via pySigma plugins) and save the outputs side by side.

## Client deliverable
Sigma rules with Splunk and KQL translations.

## Tools
Sigma, sigma-cli / pySigma

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D5 Cloud Security Operations · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- SIEM use cases and correlation
- Portability and interoperability (avoiding vendor lock-in)
- Audit and accountability requirements (800-171 3.3)

**Practice question** (my own exam-style question, not from an official question bank):

In cloud computing, portability refers to:

- **A.** The ability of services to exchange data
- **B.** The ability to move applications/data between providers with minimal rework
- **C.** Accessing services from any device
- **D.** Automatic scaling across regions

<details><summary>Answer</summary>

**B.** Portability = moving between providers. Interoperability = working together. Both are CCSP Domain 1 terms.
</details>

## Interview talking point
"I wrote vendor-neutral Sigma detections mapped to ATT&CK and NIST 800-171, convertible to Splunk or Sentinel."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
