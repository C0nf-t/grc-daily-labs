# Lab 38: Backup & Restore Test

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Silverline Dental Group |
| **Industry** | Dental practice group |
| **Environment** | 14 practices, imaging files and practice management database on a file server |
| **Your role** | IT resilience consultant |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Silverline's backups 'succeed' every night according to the dashboard, but nobody has ever restored from them. Their cyber insurer now asks for evidence of restore testing, and HIPAA requires a tested contingency plan.

## The ask
> "Prove we can actually restore, and tell us how long it takes."

## Regulatory & framework landscape
- **HIPAA 164.308(a)(7):** contingency plan (data backup, disaster recovery, testing and revision).
- **3-2-1-1-0 backup rule:** 3 copies, 2 media, 1 offsite, 1 immutable/offline, 0 errors on restore verification.
- **CIS Control 11:** data recovery.

## Industry controls to know
- Full vs incremental vs differential backups
- Encrypted backups
- Restore testing with integrity verification
- Measured RTO vs target

## Your engagement tasks
1. Install `restic` (free, `brew install restic`). Create a fake practice folder (~200 files) and an encrypted local repository, and take a backup.
2. Change and delete some files, take a second (incremental) backup, then **simulate ransomware** by deleting the folder.
3. Write `restore_test.sh` that restores to a new path, times it, and verifies SHA-256 hashes of every file against a pre-backup manifest.
4. Write `RESTORE_EVIDENCE.md` with the measured restore time vs the RTO, the integrity result, and what you'd change for an immutable offsite copy.

## Client deliverable
Restore test evidence with measured RTO and integrity verification.

## Tools
restic, Bash, shasum

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D4 Incident Management |
| **CISA** | D4 IS Operations & Business Resilience |
| **CCSP** | D3 Cloud Platform & Infrastructure Security |

**Exam concepts to reinforce while you work:**
- Full vs incremental vs differential backups
- 3-2-1 (+immutable) strategy
- Restore testing is what proves backups work

**Practice question** (my own exam-style question, not from an official question bank):

What MOST ensures backups will be usable in a disaster?

- **A.** Regular restore testing
- **B.** Storing backups on-site
- **C.** Encrypting backups
- **D.** Daily backup success notifications

<details><summary>Answer</summary>

**A.** A 'successful' backup job proves nothing until you've restored and verified the data.
</details>

## Interview talking point
"I tested backup restores with hash verification and measured RTO, producing HIPAA contingency-plan and cyber-insurance evidence."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
