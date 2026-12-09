# Lab 24: KQL Threat Hunting

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Redwood Coast Hotels |
| **Industry** | Hospitality |
| **Environment** | 40 hotels, Microsoft 365 + Sentinel, POS systems processing cards |
| **Your role** | Threat hunter |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Hotel chains are frequent targets for social-engineering attacks on help desks and identity. Redwood's CISO wants a proactive hunt for suspicious sign-ins and admin activity before peak season.

## The ask
> "Hunt our identity logs and tell us whether anything looks wrong."

## Regulatory & framework landscape
- **PCI DSS v4.0.1 Req 10 (logging) and 11 (testing), including 10.4.1.1 automated log review**
- **State breach notification laws:** guest PII and payment data.
- **MITRE ATT&CK:** T1078 Valid Accounts, T1110 Brute Force, T1098 Account Manipulation.

## Industry controls to know
- Sign-in anomaly hunting
- Privileged role assignment monitoring
- Documented hunt hypotheses

## Your engagement tasks
1. Open Microsoft's free **Log Analytics demo workspace** (`aka.ms/LADemo`, sign in with a free Microsoft account).
2. Write 3 hypothesis-driven KQL hunts (e.g. many failed sign-ins then a success, rare countries, new admin role assignments). Adapt your Lab 12 KQL conversions where the tables fit.
3. Save the queries in `hunts/*.kql` with a header comment: hypothesis, ATT&CK ID, data source.
4. Write `HUNT_REPORT.md` with the results (or 'no findings' plus why that's still useful) and recommendations.

## Client deliverable
Saved KQL hunts and a hunt report.

## Tools
KQL, Azure Log Analytics demo workspace

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- Threat hunting (proactive, hypothesis-driven) vs monitoring (reactive)
- Log review requirements
- ATT&CK-based hypotheses

**Practice question** (my own exam-style question, not from an official question bank):

Threat hunting differs from security monitoring because it:

- **A.** Relies only on automated alerts
- **B.** Proactively searches for threats that evaded existing detections
- **C.** Is performed only after an incident
- **D.** Is the auditor's responsibility

<details><summary>Answer</summary>

**B.** Hunting assumes compromise and looks for what alerts missed.
</details>

## Interview talking point
"I ran hypothesis-driven KQL hunts mapped to ATT&CK for a hospitality company under PCI DSS logging requirements."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
