# Lab 13: ATT&CK Coverage Map

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Riverbend Regional Water Authority |
| **Industry** | Critical infrastructure (water utility) |
| **Environment** | IT network plus cloud-hosted billing and SCADA historian, a 3-person IT team |
| **Your role** | Security advisor to the board |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Following federal alerts about attacks on water utilities, Riverbend's board asked: which attacker techniques can we detect, and where are we blind?

## The ask
> "Give us a picture of our detection coverage that a non-technical board can understand."

## Regulatory & framework landscape
- **CISA Cross-Sector Cybersecurity Performance Goals (CPGs):** baseline practices for critical infrastructure.
- **EPA / America's Water Infrastructure Act (AWIA):** risk and resilience assessments.
- **MITRE ATT&CK (Enterprise + Cloud + ICS matrices)**

## Industry controls to know
- Detect valid-account abuse (T1078)
- Detect impair defenses (T1562)
- Detect remote access tooling
- Asset inventory as a prerequisite for coverage

## Your engagement tasks
1. List your detections from Labs 11–12 with their ATT&CK technique IDs.
2. Open the free web **ATT&CK Navigator**, create a layer, color covered techniques green, and mark 5 priority gaps red.
3. Export the layer JSON to `riverbend_layer.json` and a screenshot to `coverage.png`.
4. Write `BOARD_BRIEF.md`: half a page in plain English, covering what we can see, the top 3 blind spots, and which CPG each fix supports.

## Client deliverable
Navigator layer, coverage heatmap, and board brief.

## Tools
MITRE ATT&CK Navigator (free, web), JSON

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance · D4 Incident Management |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- Reporting to the board: risk posture vs appetite, not raw technical metrics
- Detection coverage gaps
- Critical infrastructure baselines

**Practice question** (my own exam-style question, not from an official question bank):

What information is MOST appropriate to report to the board of directors about security?

- **A.** List of security tools deployed
- **B.** Number of blocked attacks per day
- **C.** Patch counts by server
- **D.** Risk posture and trends relative to risk appetite

<details><summary>Answer</summary>

**D.** Boards oversee risk against appetite. Operational metrics belong at management level.
</details>

## Interview talking point
"I mapped detection coverage to MITRE ATT&CK and briefed a utility board on blind spots in plain language."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
