# Bash Scripting for Blue Team

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

## Executive summary

The report documents unsafe filename handling, validation blocks, scheduled jobs, firewall thresholds, monitoring timeouts and incomplete process lookups.

## Evidence and scope

Script source and terminal screenshots. The [original illustrated report](https://github.com/sudoroot-ux/LetsDefend-Bash-Scripting-for-Blue-Team/blob/main/LetsDefend_Bash_Scripting_for_Blue_Team_Writeup.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Inspect input validation and control flow; compare static code with observed output; examine cron and listening ports; record errors instead of assuming scripts succeed.

## Analysis and evidence

| Review area | Evidence | Result |
|---|---|---|
| Input validation | E03–E05 | Unrestricted filename input and validation branches; rejection observed |
| Loop control | E06 | Counter increments instead of decrementing |
| Scheduled automation | E07–E09 | Cron and mail/firewall logic inspected; no blocking outcome established |
| Network monitoring | E10–E11 | Five timeout rows in one observed cycle |
| Process auditing | E13–E15 | sshd identified; repeated process-ID syntax errors |

For engineering follow-up, use test fixtures for valid/invalid inputs, simulate a timeout, and verify that firewall actions are logged and require explicit approval. These are proposed checks, not completed tests.

## Defensive implications

Use least privilege, strict input validation, dry runs, audit logging and review before automatic blocking.

## Limitations

No final score, trap or ps runtime evidence, or completed exit-status output; one lesson answer remains disputed.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to portfolio](../../README.md)
