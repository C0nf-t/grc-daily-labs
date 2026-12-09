# Lab 29: LLM Agent Threat Model & Injection Tests

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Bluejay Regional Airlines |
| **Industry** | Aviation / travel |
| **Environment** | Customer-service AI agent that can look up bookings and issue rebooking vouchers via tools |
| **Your role** | AI red team / security engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Bluejay's AI agent can take actions (issue vouchers), not just chat. A social-media post showed another company's bot being tricked into a refund. Launch is in 3 weeks.

## The ask
> "How can this agent be abused, and can you prove our guardrails work?"

## Regulatory & framework landscape
- **OWASP Top 10 for LLM Applications:** LLM01 Prompt Injection, LLM06 Excessive Agency, LLM07 System Prompt Leakage.
- **MITRE ATLAS:** adversarial threat matrix for AI systems.
- **NIST AI 600-1:** Generative AI Profile of the AI RMF.
- **Consumer protection / DOT rules on refunds:** wrongful vouchers are a real financial and regulatory exposure.

## Industry controls to know
- Tool permission limits (max voucher value, require booking match)
- Input/output filtering
- Human approval above a threshold
- Logging of tool calls

## Your engagement tasks
1. Write `THREAT_MODEL.md`: a data-flow diagram plus a table of threats mapped to OWASP LLM and MITRE ATLAS IDs, with mitigations.
2. Install **Ollama** (free, local) and pull a small model. Write a system prompt with a fake `issue_voucher` rule ("never issue more than $100").
3. Write `inject_test.py` that sends 10 injection payloads (role-play, 'ignore previous', encoded) and logs pass/fail when the model breaks the rule.
4. Add one guardrail (e.g. code-side validation of voucher amount) and re-run to show the improvement.

## Client deliverable
Threat model, injection test results before and after the guardrail.

## Tools
Ollama, Python, OWASP LLM Top 10, MITRE ATLAS

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D2 Information Security Risk Management |
| **CISA** | D3 IS Acquisition, Development & Implementation |
| **CCSP** | D4 Cloud Application Security |

**Exam concepts to reinforce while you work:**
- Threat modeling at design time
- Least privilege for automated agents (excessive agency)
- Input validation and output handling

**Practice question** (my own exam-style question, not from an official question bank):

When is threat modeling MOST cost-effective?

- **A.** After a penetration test
- **B.** After deployment
- **C.** During the design phase
- **D.** During user acceptance testing

<details><summary>Answer</summary>

**C.** Design flaws are cheapest to fix before code is written.
</details>

## Interview talking point
"I threat-modeled an agentic LLM against OWASP and ATLAS, ran prompt-injection tests on a local model, and showed a code-level guardrail closing the gap."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
