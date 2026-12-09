# Advanced PowerShell for Blue Team

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report examines SecureString, SMTP credential construction, event queries, threat intelligence parsing, update auditing and cross-platform path handling.

## Evidence and scope

Read-only PowerShell source inspection and quiz screenshots. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Trace credentials and data flow; identify event log and service cmdlets; inspect error handling; distinguish static findings from runtime validation.

## Analysis and evidence

| Topic | Evidence | Outcome |
|---|---|---|
| Credential handling | E01 | Credential object and mail logic located by source inspection |
| Threat intelligence | E02 | XML parsing and extraction of source IP and target username |
| Update auditing | E03 | Title and IsDownloaded selected |
| Forensics | Lesson 5–6 | Event, service and system queries reviewed |

`SecureString` is not a full secrets manager. The legacy mail and WMI examples should not be treated as production recommendations without compatibility, security and delivery testing. No live alert or API result is claimed.

## Defensive implications

Prefer supported secret storage and structured logs; test thresholds and alert delivery in an isolated environment before deployment.

## Limitations

No script execution, email delivery, API calls or actual incident findings claimed; final grading unavailable.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
