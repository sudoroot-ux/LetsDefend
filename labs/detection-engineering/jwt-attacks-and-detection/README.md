# JWT Attacks and Detection

> LetsDefend training analysis | Kadir Oruç | 4 December 2026 | Detection Engineering / Incident Response

[Download the illustrated technical report (PDF)](report.pdf)

**PDF edition:** Preserved training synthesis

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Scope and methodology](#scope-and-methodology) · [Analysis and evidence](#analysis-and-evidence) · [Proposed detection and response](#proposed-detection-and-response) · [Limitations](#limitations) · [References](#references)

## Executive summary

This report examines three supplied JWT Key ID (`kid`) attack scenarios. The course was completed (eight lessons, eleven questions); the learner-provided badge screenshot is reproduced in the PDF. The examples support attempted or suspected injection classifications, not successful exploitation.

## Scope and methodology

The work consisted of interpreting two supplied server-log excerpts and one example JWT header, identifying the trust boundary, distinguishing observed behaviour from inference, and documenting proposed defensive validation. No live system, raw dataset, or executed exploit was available. Documentation was AI-assisted.

A signed JWT contains a JOSE header, claims payload and signature. Base64URL decoding is not cryptographic verification. The optional `kid` header parameter identifies key material; it must never be trusted to select arbitrary database values, commands or files. A payload field with the same name is not the standard JOSE header parameter.

## Analysis and evidence

| ID | Observed training evidence | Assessment | Confidence boundary |
|---|---|---|---|
| JWT-001 | Normal key lookup and SQL syntax error near `UNION` | Suspected UNION-based SQL injection (CWE-89) | Query manipulation and authentication bypass unconfirmed |
| JWT-002 | Application log explicitly reports attempted command injection in `kid` | OS command injection attempt (CWE-78); potential RCE | No process execution or compromise established |
| JWT-003 | Parent-directory references in `kid`, targeting a Linux system file | Directory traversal attempt (CWE-22) | No successful file access, disclosure or key substitution established |

A suspicious identifier alone does not prove exploitation. A database syntax error can have benign causes. The actual resolved path depends on application context. A known or empty file can only undermine signature verification when the application and cryptographic library accept unsafe key material.

## Proposed detection and response

Collect structured application, authentication, proxy, database and EDR events. Record request identifiers, timestamps, source IPs, parsed key IDs, key retrieval outcomes, signature verification results and access decisions without storing full tokens or secrets. Correlate unusual key IDs, SQL errors, shell syntax or traversal patterns with subsequent activity. Tune for legitimate key rotation; an absent optional key identifier alone is not an attack indicator.

Investigate relevant database queries, service child processes, file-access telemetry and subsequent authentication outcomes. Preserve evidence, escalate material findings, and contain confirmed compromise. Review trusted key mappings, algorithm and claims validation, parameterised database queries, removal of shell-based key retrieval, directory restrictions, least privilege and key revocation procedures.

## Limitations

The supplied examples lack timestamps, complete request records, raw logs and independent execution results. No detection rule testing, live exploitation or remediation was performed. The report contains a cropped monochrome rendering of the learner's badge screenshot; it establishes course completion only.

## References

- [LetsDefend — JWT Attacks and Detection](https://app.letsdefend.io/training/lessons/jwt-attacks-and-detection)
- [RFC 7519 — JSON Web Token](https://www.rfc-editor.org/rfc/rfc7519)
- [RFC 7515 — JSON Web Signature, section 4.1.4](https://www.rfc-editor.org/rfc/rfc7515#section-4.1.4)
- [RFC 8725 — JWT Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html), [CWE-78](https://cwe.mitre.org/data/definitions/78.html), [CWE-22](https://cwe.mitre.org/data/definitions/22.html)

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
