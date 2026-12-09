# AWS CloudWatch

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The earliest visible XSS-like payload is on line 876 at 2023-10-03 20:58:54 UTC, from 217.131.121.78. The name parameter is the strongest candidate; 61 matching lines include benign traffic.

## Evidence and scope

Apache-style CSV access logs represented in terminal screenshots. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Inspect file metadata; filter endpoint requests; inspect encoded payloads and timestamp order; distinguish candidate matches from confirmed malicious requests.

## Analysis and evidence

| UTC time | Observation | Evidence |
|---|---|---|
| 2023-10-03 20:57:50–20:58:54 | Ordinary parameter values | E03, p. 2 |
| 20:58:54 | First visible script-tag payload in xss, line 876 | E03 |
| 20:58:55 onward | Repeated crafted name values | E04, E06–E07 |

```bash
grep -in 'trick.php' log.csv | head -n 20
```
The initial SQL injection hypothesis was weakened by nonspecific punctuation matches. Script tags and JavaScript patterns instead support XSS probing. The first explicit payload uses xss, while name is the repeated target; the vulnerable parameter is unconfirmed. HTTP 200 does not establish execution.

## Defensive implications

Correlate request IDs, response codes and application logs; do not equate an XSS probe with successful browser execution.

## Limitations

Original CSV unavailable; hash is screenshot-reported, not independently verified. First visible event is not necessarily the start of the attack.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
