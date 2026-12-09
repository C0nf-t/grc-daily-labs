# Lab 34: Audit Report & Follow-Up

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Mesa Unified School District |
| **Industry** | K-12 public education |
| **Environment** | 45 schools, Google Workspace, student information system, state auditor oversight |
| **Your role** | IT audit lead |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Your fieldwork at Mesa found weak admin access controls, untested backups and no vendor reviews for edtech apps holding student data. The superintendent wants the report, and IT has already pushed back on one finding.

## The ask
> "Write the report so the board understands it, and track what management commits to fix."

## Regulatory & framework landscape
- **GAO Government Auditing Standards (Yellow Book):** for public-sector audits.
- **FERPA:** student records. **State student data privacy laws.**
- **CIS Controls v8 IG1:** a practical baseline for districts with limited budgets.

## Industry controls to know
- Finding structure: condition, criteria, cause, effect, recommendation
- Management response with owner and date
- Follow-up audit of remediation

## Your engagement tasks
1. Write `AUDIT_REPORT.md` with an executive summary, scope, overall rating, and 3 findings in **condition / criteria / cause / effect / recommendation** format with risk ratings.
2. Add a management response for each finding. For the disputed one, show how the auditor handles disagreement (report it with both views and keep your independence).
3. Build `followup.csv` (finding, owner, due date, status) and `followup.py` that flags overdue items for the board.
4. Add a 3-line note on why the auditor **doesn't** fix the issues personally (independence).

## Client deliverable
Board-ready audit report and remediation tracker.

## Tools
Markdown, Python

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance |
| **CISA** | D1 Information System Auditing Process |
| **CCSP** | D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Finding attributes: condition, criteria, cause, effect, recommendation
- Auditor independence (report, don't fix)
- Follow-up on management action plans

**Practice question** (my own exam-style question, not from an official question bank):

Management disagrees with a significant audit finding. The auditor should:

- **A.** Report the finding including management's response
- **B.** Delay the report indefinitely
- **C.** Remove the finding
- **D.** Fix the issue to resolve the disagreement

<details><summary>Answer</summary>

**A.** The auditor keeps independence by reporting both views. Fixing issues would impair independence.
</details>

## Interview talking point
"I wrote a public-sector IT audit report using the 5-attribute finding format and built a remediation follow-up tracker."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
