# Lab 39: Ransomware Tabletop Exercise

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Metro Regional Transit |
| **Industry** | Public transportation |
| **Environment** | Bus and light rail, fare payment system, dispatch, public website |
| **Your role** | Incident response facilitator |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Metro has an incident response plan nobody has practiced. Federal security directives for rail require incident response planning and reporting, and a ransomware attack on dispatch would strand commuters.

## The ask
> "Run an exercise that shows us where our plan breaks before an attacker does."

## Regulatory & framework landscape
- **TSA Security Directives for rail:** cybersecurity coordinator, incident reporting to CISA, IR plan.
- **CISA Tabletop Exercise Packages (CTEPs):** free scenario templates.
- **NIST SP 800-84:** test, training and exercise programs.
- **NIST SP 800-61 Rev. 3:** incident response.

## Industry controls to know
- Exercise types: checklist, tabletop, simulation, parallel, full interruption
- Roles and decision authority (who decides to pay or not pay, or to shut down fare systems?)
- Internal/external communication plan
- After-action report and corrective action plan

## Your engagement tasks
1. Write `SCENARIO.md`: objectives, participants (roles), assumptions, and 5 timed **injects** (ransom note on dispatch, fare system down, media call, data posted on leak site, regulator reporting clock).
2. Write `run_tabletop.py` that reveals injects one at a time and records the answers you give as each role.
3. Play through it yourself (or with a friend). It takes about 20 minutes.
4. Write `AFTER_ACTION.md`: what went well, gaps found, and a corrective action plan with owners.

## Client deliverable
Tabletop package and after-action report.

## Tools
Python, Markdown, CISA CTEP (reference)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- Plan test types: checklist → tabletop → simulation → parallel → full interruption
- Roles, decision authority, communications
- After-action reports

**Practice question** (my own exam-style question, not from an official question bank):

Which test validates team roles and decisions with the LEAST disruption to operations?

- **A.** Parallel test
- **B.** Tabletop exercise
- **C.** Simulation test
- **D.** Full interruption test

<details><summary>Answer</summary>

**B.** Tabletops are discussion-based, with no systems affected, so they're ideal for testing decisions and roles.
</details>

## Interview talking point
"I designed and facilitated a ransomware tabletop for a transit agency and produced an after-action report with a corrective action plan."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
