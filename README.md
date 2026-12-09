# GRC & Cloud Security Engineering Daily Labs

Hands-on labs of 30–45 minutes covering **multi-cloud security, detection engineering, policy as code, compliance as code, AI security & compliance, and security automation**.

**Each lab is a consulting case study.** A fictional client in a different industry (banking, healthcare, defense manufacturing, water utilities, airlines, law, biotech and more) brings a real problem, and I solve it with code mapped to the real regulations and frameworks of that industry. **See the [Case Study Index](CASE_STUDIES.md).**

**Built for certification.** Every lab maps to **CISM, CISA and CCSP** exam domains, with exam concepts and a practice question. See [CERT_ALIGNMENT.md](CERT_ALIGNMENT.md) for the domain coverage matrix.

**Built for $0.** 37 of the 45 labs run locally with free, open-source tools. The 8 cloud labs use no-charge free-tier accounts in two short, time-boxed sprints, with teardown steps built in. See [COST_SAFETY.md](COST_SAFETY.md).

## Skills demonstrated

| Area | Tools / Frameworks |
|---|---|
| Multi-Cloud Security | AWS (IAM, S3, CloudTrail, GuardDuty, Security Hub), Azure (Azure Policy, Defender for Cloud, Entra ID), GCP (Security Command Center, Cloud Asset Inventory) |
| Detection Engineering | Sigma, KQL, MITRE ATT&CK, CloudTrail log analysis, alert normalization |
| Policy as Code | OPA / Rego, Conftest, Checkov, Trivy, Azure Policy |
| Compliance as Code | Control crosswalks, automated evidence, CI gates |
| AI Security & Compliance | HIPAA, PIPEDA, GDPR, POPIA, EU AI Act, NIST AI RMF, OWASP Top 10 for LLMs, Microsoft Presidio |
| Automation | Python, Bash, PowerShell, GitHub Actions |
| IT Audit & Assurance | Risk-based audit planning, ITGC testing & sampling, segregation of duties, audit reporting, SOC 2 / CSA STAR vendor review |
| Risk & Resilience | Quantitative risk (ALE, FAIR-style Monte Carlo), BIA (RTO/RPO), restore testing, tabletop exercises, security strategy & KPI/KRI metrics |
| Cloud Data & App Security | Data discovery & classification, envelope encryption & crypto-shredding, SBOM (Syft/Grype), SAST/SCA (Semgrep), STRIDE, OIDC/JWT |
| Advisory | Risk registers, IR playbooks, board memos, M&A due diligence, regulator responses |
| Industries covered | 45 (see [Case Study Index](CASE_STUDIES.md)) |
| Certifications targeted | CISM · CISA · CCSP (see [CERT_ALIGNMENT.md](CERT_ALIGNMENT.md)) |

## Cost legend
- 🟢 **Free / local.** Runs on your laptop, with no account or card needed.
- 🟡 **Cloud free tier.** Uses a no-charge free-tier account. Requires teardown that same day, and the lab has a 🚨 teardown box.

## Curriculum

### Week 1: GRC Automation Foundations 🟢
| # | Lab | Output | Framework |
|---|---|---|---|
| 01 | Risk register scorer | Python script that scores risks from a CSV and outputs a Markdown heat-map report | NIST SP 800-30 |
| 02 | Healthcare control crosswalk | Python crosswalk of the HIPAA Security Rule to NIST CSF 2.0 and ISO 27001, with gap report | HIPAA, CSF 2.0, ISO 27001 |
| 03 | Leaked cloud key response | Plant a **fake** key in a test repo, catch it with gitleaks and a pre-commit hook, then write the IR playbook (disable the key first, then review logs) | NIST 800-61, CIS 3 |
| 04 | Cross-platform evidence collector | Same evidence script in Bash **and** PowerShell, producing timestamped, SHA-256-hashed JSON | SOC 2 CC7.1 |
| 05 | Engagement summary | Cross-industry patterns write-up plus a LinkedIn post | n/a |

### Week 2: Policy as Code & IaC Security 🟢
| # | Lab | Output | Framework |
|---|---|---|---|
| 06 | Rego basics | OPA policy that denies non-compliant JSON configs, with `opa test` unit tests | n/a |
| 07 | Terraform guardrails | Conftest policies that scan Terraform files without deploying (unencrypted S3, open security groups) | CIS AWS |
| 08 | Multi-cloud IaC scan | Run Checkov and Trivy on sample AWS, Azure and GCP Terraform, then compare and map findings to CIS | CIS AWS/Azure/GCP |
| 09 | Azure Policy as code | Write a custom Azure Policy definition (JSON) and the matching Rego policy, then compare the two approaches | CIS Azure |
| 10 | CI gate | GitHub Actions workflow (free on public repos) that runs Labs 06–09 on every PR and fails on violations | SOC 2 CC8.1 |

### Week 3: Detection Engineering & Logging 🟢
| # | Lab | Output | Framework |
|---|---|---|---|
| 11 | CloudTrail hunter | Python script that parses sample CloudTrail JSON and flags root use, console logins without MFA, and StopLogging | CIS AWS 1.7, 3.x |
| 12 | Sigma rules | Write Sigma rules for Lab 11's detections, validate them, and convert them with `sigma-cli` | MITRE ATT&CK |
| 13 | ATT&CK coverage map | Map your detections to techniques and export a free ATT&CK Navigator layer | MITRE ATT&CK |
| 14 | Multi-cloud alert normalizer | Normalize sample GuardDuty, Defender and SCC findings into one schema, enriched with ATT&CK mapping and severity | NIST 800-53 SI-4 |
| 15 | Centralized logging architecture | Diagram of logging across AWS, Azure and GCP (Mermaid, which renders on GitHub), plus a logging standard policy | NIST 800-53 AU family |

### Week 4: AWS Cloud Sprint 🟡 (5 consecutive days, ends with teardown)
| # | Lab | Output | Framework |
|---|---|---|---|
| 16 | Secure account baseline | Free plan account, root MFA, $1 budget alert, admin user, one CloudTrail trail | CIS AWS 1.x |
| 17 | IAM least privilege | Use IAM Access Analyzer `validate-policy` on bad policies and write least-privilege versions | CIS AWS 1.16 |
| 18 | S3 posture checker | boto3 script that reports encryption, public access block and versioning status | CIS AWS 2.1.x |
| 19 | GuardDuty + Security Hub | Enable both, generate **sample** findings, export them to Lab 14's normalizer, then **disable both the same day** | NIST CSF DE.CM |
| 20 | Prowler + full teardown | Run a Prowler scan and build a remediation report, then complete the full teardown with `cost-sweep.sh` | CIS AWS Benchmark |

### Week 5: Azure & GCP Sprint 🟡 + KQL 🟢
| # | Lab | Output | Framework |
|---|---|---|---|
| 21 | Azure Policy in the cloud | Free Azure account with a budget alert, assign Lab 09's policy, and review compliance results. Delete the resource group. | CIS Azure |
| 22 | Defender for Cloud secure score | Free Foundational CSPM only: export recommendations and map them to CIS Azure. **No paid Defender plans.** | CIS Azure |
| 23 | GCP asset & IAM review | GCP free trial: Cloud Asset Inventory export, then a Python check for primitive roles and public buckets. Shut down the project. | CIS GCP |
| 24 | KQL hunting 🟢 | Translate Lab 12's Sigma rules into KQL and run them in Microsoft's free Log Analytics demo workspace | MITRE ATT&CK |
| 25 | Exec memo + cost audit | One-page memo turning cloud findings into business risk, plus proof the bill shows $0 | Advisory |

### Week 6: AI Security & Compliance 🟢
| # | Lab | Output | Framework |
|---|---|---|---|
| 26 | AI scribe data-flow map | Mermaid data-flow diagram of a fictional AI medical scribe, marking where PHI is collected, processed and stored | HIPAA, GDPR Art. 30 |
| 27 | PHI redaction before LLM | Microsoft Presidio (local, free) strips PHI/PII from text before it reaches a model, with a test suite | HIPAA minimum necessary |
| 28 | Global privacy crosswalk for AI hiring | Requirements matrix for GDPR, PIPEDA/Law 25, POPIA, NYC LL144 and the EU AI Act, with a Python readiness scorer | GDPR, PIPEDA, POPIA, NYC LL144 |
| 29 | LLM agent threat model + injection tests | Threat model against the OWASP LLM Top 10 and MITRE ATLAS, plus a prompt-injection test harness against a local model (Ollama) | OWASP LLM01 |
| 30 | AI governance pack (capstone) | EU AI Act tier classifier, NIST AI RMF mapping and AI inventory YAML, linked into one portfolio summary | EU AI Act, NIST AI RMF |

### Week 7: The Auditor's Toolkit 🟢 (CISA focus)
| # | Lab | Output | Framework |
|---|---|---|---|
| 31 | Risk-based IT audit plan | Weighted audit universe ranked to fit a 400-hour budget, plus audit charter | IIA Standards, ITAF, NERC CIP |
| 32 | ITGC testing: terminated user access | Reproducible random sample + full-population test, written up as an audit workpaper | SOX 404 ITGC, GLBA |
| 33 | Segregation of duties analysis | SoD conflict detector with remediation and compensating controls | SOC 1 (SSAE 18), COSO |
| 34 | Audit report & follow-up | 5-attribute findings, management responses, overdue-action tracker | GAO Yellow Book, FERPA |
| 35 | Cloud vendor assurance review | SOC 2 Type II + CSA CAIQ scoring, CUECs, approval conditions | CSA CCM/STAR, HIPAA BAA |

### Week 8: Governance, Risk & Resilience 🟢 (CISM focus)
| # | Lab | Output | Framework |
|---|---|---|---|
| 36 | Quantitative risk: ALE & Monte Carlo | SLE/ALE/ROSI calculation and loss-range simulation for a CFO business case | FAIR |
| 37 | Business impact analysis | MTD/RTO/RPO tiers with dependency-ordered recovery | ISO 22301, NIST 800-34 |
| 38 | Backup & restore test | restic backup, simulated ransomware, timed and hash-verified restore | HIPAA 164.308(a)(7), CIS 11 |
| 39 | Ransomware tabletop exercise | Inject-driven scenario runner and after-action report | NIST 800-84, CISA CTEP |
| 40 | Security strategy & metrics | 1-year strategy, risk appetite, RACI, KPI/KRI board dashboard | NIST CSF 2.0 Govern |

### Week 9: Cloud Data & Application Security 🟢 (CCSP focus)
| # | Lab | Output | Framework |
|---|---|---|---|
| 41 | Data discovery & classification | Sensitive data scanner with Luhn-validated card detection and classification standard | CSA data lifecycle, PCI Req 3 |
| 42 | Key management & crypto-shredding | Envelope encryption, key rotation and per-tenant crypto-shredding demo | PCI 3.6–3.7, NIST 800-57/88 |
| 43 | Container security & SBOM | CycloneDX SBOM, image scans, hardened Dockerfile | NIST SSDF, EO 14028 |
| 44 | AppSec pipeline: STRIDE, SAST & SCA | Threat model, Semgrep + pip-audit before/after fixes | OWASP API Top 10, ASVS |
| 45 | Federation & token security | JWT forgery tests vs strict validation, OIDC + PKCE design | OIDC, NIST 800-63B |

## Repo structure
```
labs/NN-lab-name/README.md   # problem, approach, mapping, lessons, cost
scripts/cost-sweep.sh        # read-only check for leftover billable cloud resources
COST_SAFETY.md               # free-tier rules and teardown checklists
CASE_STUDIES.md              # client, industry and regulations for every lab
CERT_ALIGNMENT.md            # CISM / CISA / CCSP domain coverage and study loop
LAB_TEMPLATE.md
```

## Progress
- [ ] Week 1  - [ ] Week 2  - [ ] Week 3  - [ ] Week 4 (AWS 🟡)  - [ ] Week 5 (Azure/GCP 🟡)  - [ ] Week 6  - [ ] Week 7 (CISA)  - [ ] Week 8 (CISM)  - [ ] Week 9 (CCSP)
