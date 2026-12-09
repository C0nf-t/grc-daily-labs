# Lab 43: Container Security & SBOM

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Voltera Semiconductors |
| **Industry** | Semiconductors |
| **Environment** | Chip design tools and internal apps shipped as containers. Government customers ask for SBOMs. |
| **Your role** | Supply chain security engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
A federal customer now requires Voltera to attest to secure development practices and provide SBOMs. Voltera's containers run as root on old base images, and nobody knows what libraries are inside.

## The ask
> "Tell us what's in our containers, what's vulnerable, and give us something we can hand the customer."

## Regulatory & framework landscape
- **NIST SP 800-218 (SSDF):** secure software development framework, the basis of federal self-attestation.
- **Executive Order 14028 and CISA SBOM minimum elements**
- **SLSA:** supply-chain integrity levels. **CIS Docker Benchmark.**
- **Export controls (EAR):** semiconductor IP sensitivity raises the stakes.

## Industry controls to know
- SBOM per image
- Vulnerability scanning of images (SCA)
- Minimal, non-root, pinned base images
- Signed artifacts

## Your engagement tasks
1. Write a deliberately weak `Dockerfile` (`FROM python:3.8`, runs as root, `latest` tags, secrets in ENV) and scan it with `trivy config .` (no Docker needed).
2. Generate an SBOM for a public image with `syft python:3.8-slim -o cyclonedx-json > sbom.json`, then scan it with `grype sbom:sbom.json` (both free, pull directly from the registry).
3. Write a hardened Dockerfile (slim/distroless, pinned digest, non-root `USER`, no secrets), then re-scan and compare.
4. Write `SUPPLY_CHAIN.md`: before/after vulnerability counts, SBOM explanation for the customer, and which SSDF practices this supports.

## Client deliverable
SBOM, before/after scans, and a customer-facing supply chain summary.

## Tools
Trivy, Syft, Grype (all free)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D3 IS Acquisition, Development & Implementation |
| **CCSP** | D4 Cloud Application Security · D3 Cloud Platform & Infrastructure Security |

**Exam concepts to reinforce while you work:**
- Software supply chain security and SBOM
- Software composition analysis (SCA)
- Hardened, minimal, immutable images

**Practice question** (my own exam-style question, not from an official question bank):

An SBOM PRIMARILY helps an organization to:

- **A.** Quickly identify affected components when a new vulnerability is disclosed
- **B.** Replace vulnerability scanning
- **C.** Enforce code signing
- **D.** Encrypt container images

<details><summary>Answer</summary>

**A.** Knowing what's inside lets you answer 'are we affected?' in minutes when the next Log4Shell happens.
</details>

## Interview talking point
"I generated CycloneDX SBOMs, scanned and hardened container images, and mapped the work to NIST SSDF for a semiconductor company's federal attestation."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
