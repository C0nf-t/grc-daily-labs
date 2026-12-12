# Lab 01: Risk Register Scorer

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Lakeshore Community Credit Union |
| **Industry** | Financial services (credit union) |
| **Environment** | 45,000 members, 9 branches, Microsoft 365, core banking from a vendor, a new AWS account for a member app |
| **Your role** | GRC consultant |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally (Python 3 standard library only) |

## The situation
Lakeshore's NCUA examination is in 8 weeks. The last exam noted that the risk assessment was "not updated consistently." The risk register lives in a spreadsheet that the IT manager rescores from memory each quarter, and the board receives a long table nobody reads.

## The ask
> "Score our risks the same way every time, and give the board a one-page picture of what matters most."

## Regulatory & framework landscape
- **GLBA Safeguards Rule / NCUA Part 748 (Appendix A):** credit unions must maintain an information security program based on a written risk assessment.
- **NCUA cyber incident notification rule (12 CFR 748.1(c)):** report reportable cyber incidents within 72 hours.
- **NIST SP 800-30 Rev. 1:** likelihood × impact risk assessment methodology.
- **NIST CSF 2.0 / CRI Profile:** the FFIEC Cybersecurity Assessment Tool was retired in 2025, so examiners now point institutions to these.

## Industry controls to know
- A documented, repeatable risk assessment methodology
- Board reporting on the information security program (at least annually)
- Vendor (third-party) risk for core banking and payroll providers
- Tracking residual risk after controls, not just inherent risk

## Your task
Write `score_risks.py` that:

1. **Reads** `risks.csv` with the `csv` module.
2. **Calculates for each risk:**
   - `inherent = likelihood × impact` (1–25)
   - `residual = inherent × (1 − control_effectiveness)`, rounded to 1 decimal place
   - `rating` from residual: **Critical** ≥ 15, **High** ≥ 10, **Medium** ≥ 5, otherwise **Low**
3. **Writes** `output/risk_report.md` containing:
   - A summary line with the count of risks by rating
   - A table sorted by residual score, highest first
   - A 5×5 heat map (likelihood × impact) showing risk IDs in each cell
   - A "Top 3 risks requiring treatment" section
4. **Bonus (if time allows):** add an `--threshold` argument with `argparse`. Print risks above the threshold, then exit with code 1 when any exist. You'll reuse this pattern later as a CI gate.

## Acceptance criteria
- [ ] `python3 score_risks.py` runs with no errors and creates `output/risk_report.md`
- [ ] R-002 (unencrypted S3) ranks near the top: inherent 15, control effectiveness 0.2, residual 12.0, **High**
- [ ] R-007 (AI data leakage) is **Medium** or higher. Note in your README why AI misuse belongs in a modern risk register.
- [ ] README completed with the [template](../../LAB_TEMPLATE.md) sections

## Framework mapping
| Framework | Control | Relevance |
|---|---|---|
| NIST SP 800-30 Rev.1 | Risk assessment process | Likelihood × impact scoring |
| ISO 27001:2022 | Clause 6.1.2 / 8.2 | Repeatable risk assessment |
| NIST CSF 2.0 | GV.RM, ID.RA | Risk management strategy and assessment |

## Hints (try it without them first)
- `csv.DictReader` returns every value as a string, so convert with `int()` and `float()`.
- `sorted(risks, key=lambda r: r["residual"], reverse=True)`
- Heat map: build `grid = {(l, i): [] for l in range(1, 6) for i in range(1, 6)}`, then print rows from likelihood 5 down to 1.
- `os.makedirs("output", exist_ok=True)`

## Client deliverable
`output/risk_report.md`, the one-page heat map and top-3 summary for Lakeshore's board.

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Inherent vs residual risk
- Risk treatment: mitigate, transfer, avoid, accept
- Risk owner (a business role, not IT) accepts residual risk

**Practice question** (my own exam-style question, not from an official question bank):

After controls are applied, residual risk falls within the organization's risk appetite. What should happen NEXT?

- **A.** Escalate the risk to the audit committee
- **B.** Implement additional controls to reduce risk further
- **C.** Have the risk owner formally accept the residual risk
- **D.** Transfer the residual risk through cyber insurance

<details><summary>Answer</summary>

**C.** Risk within appetite is formally accepted by the accountable risk owner. More controls would waste resources.
</details>

## Interview talking point
"I built a repeatable NIST 800-30 risk scoring tool for a credit union preparing for an NCUA exam, turning the register into a one-page board heat map and a ranked list of the top risks."

## Resume bullet (edit once done)
> Built a Python risk-scoring tool that calculates inherent and residual risk with NIST SP 800-30 methodology and generates leadership-ready heat-map reports. It replaces manual spreadsheet scoring.
