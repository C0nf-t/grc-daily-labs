# Lab 21: Azure Policy in the Cloud

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

> 🚨 **CLOUD LAB: TEARDOWN REQUIRED TODAY.** Before you start: set a phone alarm for +45 min, open a GitHub Issue "Teardown: Lab 21", and confirm your $0.01 / $1 budget alerts exist. See [COST_SAFETY.md](../../COST_SAFETY.md).

| | |
|---|---|
| **Client** | Evergreen State University |
| **Industry** | Higher education |
| **Environment** | Research labs spinning up Azure subscriptions with federal grant data |
| **Your role** | Cloud governance consultant |
| **Time** | 30–45 min |
| **Cost** | 🟡 Cloud free tier, teardown required today |

## The situation
Evergreen's research office learned that a federally funded lab must protect Controlled Unclassified Information (CUI), while the registrar handles FERPA records and financial aid handles GLBA data. Researchers deploy Azure resources with no guardrails.

## The ask
> "Prove that Azure Policy can enforce rules on research subscriptions without slowing researchers down."

## Regulatory & framework landscape
- **NIST SP 800-171:** CUI in federally funded research.
- **FERPA:** student records. **GLBA Safeguards Rule:** financial aid data (FTC enforces for universities).
- **CIS Microsoft Azure Foundations Benchmark**

## Industry controls to know
- Allowed locations
- Required tags (`data_classification`, `pi_owner`)
- Audit vs. deny effects (start with audit for researchers)

## Your engagement tasks
1. Create an **Azure free account** and set a budget alert at $1 first.
2. Create resource group `rg-lab21`, then assign your Lab 09 custom policy plus the built-in 'Require a tag on resources' policy scoped to it.
3. Try to create a non-compliant storage account to see the deny, then view the compliance results (Azure Policy is free).
4. Write `GOVERNANCE_NOTE.md` on why you'd use `audit` for researchers before switching to `deny`.

## Client deliverable
Screenshots of the deny and the compliance view, plus a governance note.

## Tools
Azure Portal / `az` CLI, Azure Policy

## 🚨 Teardown (do not skip)
- [ ] Delete resource group: `az group delete -n rg-lab21 --yes`
- [ ] Remove the policy assignments and definitions you created
- [ ] Run `./scripts/cost-sweep.sh azure` and paste the clean output into this README
- [ ] Billing page shows $0.00
- [ ] Close the "Teardown: Lab 21" GitHub Issue

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D1 Information Security Governance |
| **CISA** | D2 Governance & Management of IT |
| **CCSP** | D3 Cloud Platform & Infrastructure Security · D6 Legal, Risk & Compliance |

**Exam concepts to reinforce while you work:**
- Balancing security with business needs
- Exception process with compensating controls
- Audit-then-enforce rollout

**Practice question** (my own exam-style question, not from an official question bank):

A new security control blocks a critical business process. What should the security manager do FIRST?

- **A.** Enforce the control regardless
- **B.** Remove the control
- **C.** Escalate to the CEO
- **D.** Assess the risk with the business owner and consider an exception with compensating controls

<details><summary>Answer</summary>

**D.** Security enables the business. Assess the risk with the owner and use a formal exception process.
</details>

## Interview talking point
"I enforced data-classification and residency guardrails with Azure Policy for a university handling CUI, FERPA and GLBA data."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
