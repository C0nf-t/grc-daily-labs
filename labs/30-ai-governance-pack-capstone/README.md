# Lab 30: AI Governance Pack (Capstone)

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Polaris Mobility Group |
| **Industry** | Automotive |
| **Environment** | Automaker using AI for driver monitoring, warranty-claim fraud detection, HR screening and a marketing chatbot. Sells in the EU and North America. |
| **Your role** | AI governance lead |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Polaris's board wants one AI governance program before the EU AI Act's high-risk obligations hit. Nobody has an inventory of AI systems, let alone a risk tier for each.

## The ask
> "Inventory our AI, classify the risk of each system, and show us the governance framework."

## Regulatory & framework landscape
- **EU AI Act:** risk tiers (prohibited / high / limited / minimal). Vehicle safety components and HR screening can be high-risk.
- **ISO/IEC 42001:2023:** AI management system (certifiable).
- **NIST AI RMF 1.0:** Govern, Map, Measure, Manage.
- **UNECE R155:** vehicle cybersecurity management (for the in-vehicle AI).

## Industry controls to know
- AI system inventory
- Risk classification with rationale
- Model cards / documentation
- Accountable owner per system

## Your engagement tasks
1. Write `ai_inventory.yaml` with the 4 systems: owner, purpose, data, users, jurisdiction, vendor.
2. Write `classify.py`, a decision tree that assigns an EU AI Act tier with a rationale, and run it on the inventory.
3. Map each system to NIST AI RMF functions and ISO 42001 clauses in `governance_matrix.md`.
4. Update the repo's top-level README with a 'Portfolio highlights' section linking your 5 best labs.

## Client deliverable
AI inventory, automated risk classification, governance matrix, portfolio summary.

## Tools
Python, YAML, EU AI Act, ISO 42001, NIST AI RMF

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance · D3 Information Security Program |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Asset inventory is the foundation of governance
- Governance framework and accountability
- Emerging tech risk (AI)

**Practice question** (my own exam-style question, not from an official question bank):

What is the FIRST step in establishing governance over AI systems?

- **A.** Buy an AI security tool
- **B.** Ban public AI tools
- **C.** Write an AI acceptable use policy
- **D.** Create an inventory of AI systems in use

<details><summary>Answer</summary>

**D.** You can't classify, assess or govern systems you don't know exist.
</details>

## Interview talking point
"I built an AI governance pack (inventory, automated EU AI Act classification, ISO 42001/NIST AI RMF mapping) for a multinational automaker."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
