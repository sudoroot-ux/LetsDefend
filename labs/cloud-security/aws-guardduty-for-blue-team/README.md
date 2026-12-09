# AWS GuardDuty for Blue Team

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report records a low-severity (2) SSH password-guessing finding in us-east-1, targeting an m3.xlarge instance. The source is recorded as 198.51.100.0 (a documentation-range address).

## Evidence and scope

GuardDuty JSON finding; terminal screenshots. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Parse the finding JSON; inspect the finding type, severity, resource and network action; correlate the fields before assigning an incident verdict.

## Analysis and evidence

| Observation | Evidence | Interpretation |
|---|---|---|
| UnauthorizedAccess:EC2/SSHBruteForce; severity 2 | E02–E04, pp. 2–3 | Low-severity sample finding; not a successful compromise |
| Inbound TCP/22; count 2; blocked=false | E03–E04, p. 3 | Finding occurrences, not password attempts |
| First seen 2023-10-15 13:48:50 UTC; last seen 2023-10-16 19:06:05 UTC | E04, p. 3 | Finding window, not necessarily attack duration |

The JSON contains sample:true. The appropriate verdict is **simulated alert, authentication outcome unknown**. MITRE T1110.001 (Password Guessing) is a contextual mapping to the reported behaviour, not independent evidence of execution.

```bash
python3 -m json.tool logs.json
```


## Defensive implications

A finding is not proof of successful authentication. Correlate with SSH authentication logs, VPC Flow Logs and instance activity before containment.

## Limitations

Original JSON unavailable; reported SHA-256 was not independently recomputed. Q2 platform acceptance is unverified.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
