# Lab 42: Key Management & Crypto-Shredding

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Nova Card Services |
| **Industry** | Credit card issuing |
| **Environment** | Card management platform in the cloud. Multi-tenant storage shared with other workloads. |
| **Your role** | Cloud cryptography engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Nova's PCI assessor asked how cardholder data is encrypted, how keys are rotated, and how data is destroyed in a multi-tenant cloud where you can't shred a disk. The engineers said 'the cloud encrypts it' and got a finding.

## The ask
> "Show the assessor real key management, and how we destroy data when we can't touch the hardware."

## Regulatory & framework landscape
- **PCI DSS v4.0.1 Req 3.6–3.7:** key management procedures, rotation, split knowledge.
- **NIST SP 800-57:** key management lifecycle.
- **FIPS 140-3:** validated cryptographic modules (cloud KMS/HSM).
- **NIST SP 800-88:** media sanitization. Cryptographic erase is a recognized method.

## Industry controls to know
- Envelope encryption (DEK encrypts data, KEK encrypts DEK)
- Keys stored separately from data
- Key rotation without re-encrypting everything
- Crypto-shredding for data destruction

## Your engagement tasks
1. Install the `cryptography` library and write `envelope.py`: a per-tenant data key (AES-GCM) encrypts records, and a master key wraps each data key. Store the wrapped keys apart from the data.
2. Implement master-key rotation: re-wrap the data keys with the new key and show the records still decrypt **without** being re-encrypted.
3. Implement `crypto_shred(tenant)`: delete that tenant's data key, then show its ciphertext can never be decrypted while other tenants are unaffected.
4. Write `KEY_MGMT.md`: a lifecycle table (generate, distribute, store, rotate, revoke, destroy) mapped to PCI 3.6/3.7, plus a BYOK vs HYOK vs provider-managed comparison.

## Client deliverable
Working envelope encryption, rotation and crypto-shredding demo, plus key management procedures.

## Tools
Python `cryptography` (AES-GCM, key wrap)

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D2 Cloud Data Security · D3 Cloud Platform & Infrastructure Security |

**Exam concepts to reinforce while you work:**
- Envelope encryption; key separation from data
- Key lifecycle and rotation
- Crypto-shredding as cloud data sanitization

**Practice question** (my own exam-style question, not from an official question bank):

What is the BEST method to sanitize data in a multi-tenant cloud where physical destruction isn't possible?

- **A.** Crypto-shredding (destroying the encryption keys)
- **B.** Deleting the virtual machine
- **C.** Degaussing
- **D.** Overwriting the files

<details><summary>Answer</summary>

**A.** Without the key the ciphertext is unrecoverable. You can't degauss or shred a provider's shared disks.
</details>

## Interview talking point
"I implemented envelope encryption with key rotation and crypto-shredding to show PCI-aligned key management in a multi-tenant cloud."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
