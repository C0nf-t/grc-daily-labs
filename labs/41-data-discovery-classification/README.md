# Lab 41: Data Discovery & Classification

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Orchard Property Group |
| **Industry** | Real estate / property management |
| **Environment** | Shared drives and a cloud file share full of tenant applications, leases and payment records |
| **Your role** | Data security analyst |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Orchard is moving its file shares to the cloud. Before migrating, legal wants to know where tenants' SSNs, bank details and card numbers are sitting, because years of rental applications were scanned into random folders.

## The ask
> "Find the sensitive data and label it before it moves to the cloud."

## Regulatory & framework landscape
- **CCPA/CPRA and state SSN-protection / breach notification laws**
- **PCI DSS v4.0.1 Req 3:** don't store card data you don't need. Use PAN discovery.
- **CSA Cloud Data Security Lifecycle:** Create, Store, Use, Share, Archive, Destroy.
- **FIPS 199 / NIST SP 800-60:** impact-based categorization.

## Industry controls to know
- Data discovery before migration
- Classification scheme (Public / Internal / Confidential / Restricted)
- Data owner assigns classification
- Retention and destruction of unneeded data

## Your engagement tasks
1. Write `make_files.py` to generate ~50 fake documents, some containing fake SSNs, test card numbers (published test PANs) and bank routing numbers.
2. Write `discover.py` with regex detection plus a **Luhn check** for card numbers (cutting false positives), and assign a classification per file.
3. Output `inventory.csv` (file, data types found, classification, recommended action: migrate / encrypt / delete).
4. Write `CLASSIFICATION_STANDARD.md` (1 page) with levels, handling rules per level, and the owner's responsibilities.

## Client deliverable
Sensitive data inventory and classification standard.

## Tools
Python (re, pathlib), Luhn algorithm

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D2 Cloud Data Security |

**Exam concepts to reinforce while you work:**
- Cloud data lifecycle: Create, Store, Use, Share, Archive, Destroy
- Data discovery and classification
- Data minimization/retention

**Practice question** (my own exam-style question, not from an official question bank):

In the cloud data security lifecycle, data should be classified during which phase?

- **A.** Archive
- **B.** Store
- **C.** Create
- **D.** Use

<details><summary>Answer</summary>

**C.** Classification happens at creation so the right controls follow the data through every later phase.
</details>

## Interview talking point
"I built a pre-migration data discovery tool with Luhn-validated PAN detection and a classification standard for a property management firm."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
