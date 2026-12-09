# Lab 45: Federation & Token Security (OIDC/JWT)

> **Case study.** All companies are fictional. Regulations, frameworks and tools are real.

| | |
|---|---|
| **Client** | Fanzone Sports League |
| **Industry** | Professional sports & ticketing |
| **Environment** | Ticketing and fan app with social login, partner apps via OAuth, single sign-on for staff |
| **Your role** | Identity security engineer |
| **Time** | 30–45 min |
| **Cost** | 🟢 Free, runs locally |

## The situation
Ticket scalpers took over fan accounts and resold playoff tickets. The investigation found a partner app accepting tokens without checking their audience or expiry, and staff confusing OAuth with authentication.

## The ask
> "Explain how our login federation should work, and prove our token checks stop forged or replayed tokens."

## Regulatory & framework landscape
- **OpenID Connect / OAuth 2.0 / SAML 2.0:** federation standards.
- **NIST SP 800-63B:** authenticator assurance levels and session management.
- **OWASP API Security Top 10, API2 Broken Authentication**
- **PCI DSS v4.0.1 Req 8:** MFA and authentication for ticket purchases.

## Industry controls to know
- IdP vs relying party roles
- Token validation: signature, `iss`, `aud`, `exp`, `nbf`
- Reject `alg: none` and algorithm confusion
- MFA for high-value actions (ticket transfer)

## Your engagement tasks
1. Install `pyjwt` and write `idp.py` that issues signed RS256 tokens (generate a local keypair with `cryptography`).
2. Write `validator.py` with a **naive** check (decode without verification) and a **strict** one (verify signature, issuer, audience, expiry, algorithm allow-list).
3. Write `attacks.py` with 5 forged tokens (expired, wrong audience, `alg: none`, tampered claim, wrong signing key) and show naive accepts while strict rejects.
4. Write `FEDERATION.md`: a sequence diagram (Mermaid) of the OIDC authorization code flow with PKCE, plus a SAML vs OAuth vs OIDC comparison table.

## Client deliverable
Token validation test results and federation design doc.

## Tools
PyJWT, cryptography, Mermaid

## 🎓 Certification alignment
| Cert | Domains reinforced |
|---|---|
| **CISM** | D3 Information Security Program |
| **CISA** | D5 Protection of Information Assets |
| **CCSP** | D4 Cloud Application Security · D1 Cloud Concepts, Architecture & Design |

**Exam concepts to reinforce while you work:**
- Federation: IdP vs relying party/service provider
- SAML vs OAuth 2.0 (authorization) vs OIDC (authentication)
- Token validation and assurance levels

**Practice question** (my own exam-style question, not from an official question bank):

OAuth 2.0 is PRIMARILY designed for:

- **A.** Accounting/logging
- **B.** Authentication
- **C.** Delegated authorization
- **D.** Encryption of data in transit

<details><summary>Answer</summary>

**C.** OAuth grants delegated access. OpenID Connect adds an authentication (identity) layer on top.
</details>

## Interview talking point
"I demonstrated JWT validation attacks (alg:none, audience, expiry) and the strict validation that blocks them, with an OIDC + PKCE design for a ticketing platform."

---
*When finished, fill in the write-up sections from [LAB_TEMPLATE.md](../../LAB_TEMPLATE.md) below: what I built, how to run, sample output, lessons learned, resume bullet.*
