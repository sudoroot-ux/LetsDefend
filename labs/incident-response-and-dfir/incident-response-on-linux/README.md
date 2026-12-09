# Incident Response on Linux

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report records account, web-directory, systemd, cron and SSH authorised-key artefacts, including a suspicious PHP filename and scheduled network destination.

## Evidence and scope

Thirteen lab terminal screenshots. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Review account records, web paths, service logs, scheduled jobs and SSH key provenance; correlate ownership and timestamps before escalating.

## Analysis and evidence

| Finding | Evidence | Assessment |
|---|---|---|
| root hash in /etc/passwd | Fig. 01–02 | Abnormal storage; hash masked |
| Unexpected PHP in web root | Fig. 03–04 | Suspicious file; contents/ execution not verified |
| reverse.service | Fig. 05–08 | Start attempts and exit status 127; intended payload success not shown |
| User cron entry | Fig. 09–11 | Five-minute schedule; owner unknown |
| SSH authorised key | Final investigation | helpdesk account; actual access not established |

```bash
# Read-only triage commands documented in the report
find /var/www -type f
journalctl -u reverse.service --no-pager
```
The service question was reportedly graded “not executed”, but the journal records attempted starts and failures. The technical conclusion is stronger than the quiz label: attempted launch, successful payload execution unverified. Preserve artefacts and establish ownership before remediation.

## Defensive implications

A suspicious artefact is not proof of execution. Preserve logs and file metadata before isolation or remediation.

## Limitations

Read-only training investigation; no payload execution, outbound connection or remediation was performed.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
