# Lab 04: Cross-Platform Evidence Collector

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Northline Logistics |
| **Industry** | Transportation & logistics |
| **Environment** | 1,200 Windows laptops in depots, Linux routing servers, macOS for the dev team |
| **Your role** | Compliance automation engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Northline's largest retail customer requires a SOC 2 report. Last year the team spent three weeks screenshotting patch status and firewall settings by hand, and the auditor rejected screenshots without timestamps.

## The ask
> "Give us a script that collects the same evidence on Windows, Mac and Linux and produces something an auditor will trust."

## Regulatory & framework landscape
- **SOC 2 (AICPA TSC) CC7.1 & CC6.8:** configuration and vulnerability monitoring, malware prevention.
- **CIS Controls v8 IG1:** safeguards 4.1 (secure config), 7.3 (OS patching), 4.5 (host firewall).
- **Evidence integrity:** auditors want reproducible, time-stamped, tamper-evident evidence.

## Industry controls to know
- Endpoint patch level and OS version
- Host firewall enabled
- Disk encryption status (BitLocker / FileVault / LUKS)
- Screen-lock / inactivity timeout

## Your engagement tasks
1. Write `collect.sh` (macOS/Linux) that gathers hostname, OS version, firewall status and disk encryption status.
2. Write `collect.ps1` (PowerShell 7, free via `brew install powershell`) that gathers the same fields on Windows. You can test the logic on macOS with pwsh.
3. Both scripts output one JSON with `collected_at` (UTC ISO-8601), `collector_version`, and the fields.
4. Compute a SHA-256 of the JSON into `evidence.sha256` and write a 5-line README section on how an auditor verifies it.

## Client deliverable
Two collectors, sample JSON evidence, and a hash file.

## Tools
Bash, PowerShell 7, `shasum`/`Get-FileHash`, JSON

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D1 Information System Auditing Process · D4 IS Operations & Business Resilience |
| **CCSP** | D5 Cloud Security Operations |

**Exam concepts to reinforce while you work:**
- Evidence reliability: independent and system-generated beats auditee-provided
- Evidence integrity (hashing, timestamps)
- CAATs / audit automation

**Practice question** (my own exam-style question, not from an official question bank):

Which audit evidence is MOST reliable?

- **A.** A screenshot provided by the system administrator
- **B.** A system-generated report the auditor extracted directly
- **C.** Verbal confirmation from the IT manager
- **D.** The approved security policy document

<details><summary>Answer</summary>

**B.** Evidence obtained directly by the auditor from the system is the most objective and reliable.
</details>

## Interview talking point
"I automated SOC 2 endpoint evidence across Windows, Mac and Linux with hashed, timestamped output, replacing weeks of screenshots."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
