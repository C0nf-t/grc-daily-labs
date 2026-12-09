# Lab 14: Multi-Cloud Alert Normalizer

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Orion Managed Security |
| **Industry** | MSSP (managed security services) |
| **Environment** | Monitors 40 clients across AWS, Azure and GCP from one SOC |
| **Your role** | SOC automation engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Orion's analysts juggle three consoles with three alert formats. Severity means different things in each, so a GCP 'HIGH' and an AWS '8.0' get triaged inconsistently, and client SLAs are slipping.

## The ask
> "One format, one severity scale, ATT&CK context on every alert."

## Regulatory & framework landscape
- **OCSF (Open Cybersecurity Schema Framework):** an open, vendor-backed normalization schema used by AWS Security Lake and others.
- **NIST SP 800-53 SI-4 (system monitoring) and IR-5 (incident monitoring)**
- **MSSP SLAs:** contractual time-to-triage commitments.

## Industry controls to know
- Consistent severity mapping
- Enrichment with ATT&CK tactic/technique
- Deduplication across sources

## Your engagement tasks
1. Create 2 sample findings each in GuardDuty, Defender for Cloud and SCC format in `samples/` (model them on the field names in each vendor's docs).
2. Write `normalize.py` that maps all of them to one schema (OCSF-inspired: `time, cloud, account, resource, finding_type, severity_id 1-5, attack_technique, raw`).
3. Add a lookup table that maps finding types to ATT&CK techniques.
4. Output `normalized.jsonl` and a summary count by severity and cloud.

## Client deliverable
Normalizer script with unified output.

## Tools
Python, OCSF concepts, GuardDuty/Defender/SCC finding formats

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience |
| **CCSP** | D5 Cloud Security Operations · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- Incident classification and severity
- Triage and escalation criteria defined in the IR plan
- Normalization for consistent SOC operations

**Practice question** (my own exam-style question, not from an official question bank):

What is the PRIMARY purpose of an incident severity classification scheme?

- **A.** To reduce the number of alerts
- **B.** To assign blame for incidents
- **C.** To satisfy auditors
- **D.** To ensure consistent prioritization and escalation

<details><summary>Answer</summary>

**D.** Severity drives response priority, escalation and resourcing consistently.
</details>

## Interview talking point
"I built a normalizer that unifies GuardDuty, Defender and SCC findings into one OCSF-style schema with ATT&CK enrichment."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
