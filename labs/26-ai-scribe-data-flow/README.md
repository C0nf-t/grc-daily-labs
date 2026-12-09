# Lab 26: AI Scribe Data-Flow Map

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | MedNote AI |
| **Industry** | Health tech (AI clinical documentation) |
| **Environment** | AI scribe that records doctor-patient visits, transcribes them, and drafts notes with an LLM. On AWS, selling in the US and Ontario. |
| **Your role** | AI compliance lead |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
A hospital network's procurement team won't sign until MedNote shows exactly where patient audio and transcripts flow, which vendors touch them, and how long they're kept.

## The ask
> "Draw where PHI goes, end to end, and show us where it's protected."

## Regulatory & framework landscape
- **HIPAA Privacy & Security Rules:** MedNote is a business associate (BA). LLM and transcription vendors are subcontractor BAs.
- **Ontario PHIPA:** personal health information for Ontario customers.
- **GDPR Art. 30:** records of processing activities (useful format even outside the EU).
- **NIST AI RMF MAP function:** understand context and data flows.

## Industry controls to know
- BAAs with every PHI-touching vendor
- Encryption in transit and at rest at each hop
- Retention and deletion of audio after transcription
- No PHI used for model training without authorization

## Your engagement tasks
1. Draw a Mermaid data-flow diagram covering mic, app, API, transcription, LLM, EHR integration and storage, with trust boundaries.
2. Mark each PHI touchpoint and label the protection (encryption, BAA, retention).
3. Build `ropa.csv` (record of processing): data element, purpose, system, vendor, retention, legal basis/permission.
4. Write `PROCUREMENT_ANSWERS.md` answering the hospital's 5 likely questions.

## Client deliverable
Data-flow diagram, ROPA, procurement answers.

## Tools
Mermaid, CSV, Markdown

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D3 IS Acquisition, Development & Implementation |
| **CCSP** | D2 Cloud Data Security · D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Data flow mapping and data lifecycle
- Third-party/subprocessor data sharing
- Records of processing

**Practice question** (my own exam-style question, not from an official question bank):

What is the FIRST step in protecting data in a new cloud application?

- **A.** Buy a DLP tool
- **B.** Conduct a penetration test
- **C.** Encrypt all data
- **D.** Identify and classify the data and its flows

<details><summary>Answer</summary>

**D.** You can't protect what you haven't identified. Discovery and classification drive every control.
</details>

## Interview talking point
"I mapped PHI data flows for an AI medical scribe across HIPAA and PHIPA and answered hospital procurement questions."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
