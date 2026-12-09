# Lab 02: Healthcare Control Crosswalk

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Brightwater Pediatric Clinics |
| **Industry** | Healthcare (outpatient provider) |
| **Environment** | 6 clinics, ~250 staff, EHR hosted by a vendor, Microsoft 365 |
| **Your role** | GRC consultant |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Brightwater just failed a payer security questionnaire. Their policies reference HIPAA, but their new IT director wants to adopt NIST CSF 2.0, and a hospital partner is asking for ISO 27001 alignment. Nobody can say which controls satisfy which requirement, so every audit starts from scratch.

## The ask
> "Show me one map: if we implement a control once, which HIPAA, NIST and ISO boxes does it check, and where are our gaps?"

## Regulatory & framework landscape
- **HIPAA Security Rule (45 CFR 164.308–316):** administrative, physical and technical safeguards for ePHI. Note the proposed 2025 Security Rule update, which would make most "addressable" specs required.
- **NIST CSF 2.0:** the IT director's target framework. The new **Govern** function is the board-level piece.
- **ISO/IEC 27001:2022 Annex A:** what the hospital partner asked for.
- **HHS 405(d) HICP:** free, healthcare-specific practices sized for small providers.

## Industry controls to know
- Risk analysis (164.308(a)(1)), the #1 finding in HHS OCR enforcement actions
- Audit controls and activity review (164.312(b))
- Business associate agreements with the EHR vendor
- Workforce training and sanctions policy

## Your engagement tasks
1. Build `crosswalk.csv` with ~15 rows: `hipaa_ref, safeguard, csf_2_0, iso_27001, brightwater_status` (Implemented/Partial/Missing). Pull mappings from the free NIST OLIR / HHS crosswalk documents.
2. Write `crosswalk.py` that reads the CSV and prints coverage % per framework.
3. Have it output `gap_report.md`, listing every Missing or Partial control and every framework it affects, sorted by how many frameworks a fix would satisfy.
4. Add a 3-line "Recommendation" at the top of the report: the 3 fixes that cover the most requirements.

## Client deliverable
`gap_report.md`, a prioritized gap report the IT director can take to leadership.

## Tools
Python (csv), NIST OLIR crosswalks, HHS 405(d) HICP

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance · D3 Information Security Program |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Laws/regulations vs frameworks vs standards
- Gap analysis comes before the roadmap
- 'Test once, comply many' via control mapping

**Practice question** (my own exam-style question, not from an official question bank):

An organization must align with a new framework. What should the security manager do FIRST?

- **A.** Perform a gap analysis against the current state
- **B.** Launch awareness training on the framework
- **C.** Purchase tools that support the framework
- **D.** Rewrite all security policies

<details><summary>Answer</summary>

**A.** You can't plan or prioritize until you know the gap between current and required state.
</details>

## Interview talking point
"I built a crosswalk so one control maps to HIPAA, CSF 2.0 and ISO 27001, which cut duplicate audit effort and found the three highest-leverage fixes."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
