# Linux Memory Forensics

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report covers kernel identification, process and socket enumeration, PID/PPID correlation, open files and shell history.

## Evidence and scope

forensic.lime screenshots; Volatility 3 Framework 2.7.0. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Record image identity and hash where available; identify kernel and symbols; compare process, socket and file artefacts; distinguish observed results from potential interpretations.

## Analysis and evidence

| Observation | Evidence | Interpretation |
|---|---|---|
| Kernel 6.5.0-25-generic | E02-A/B | Symbol selection must match the dump |
| python3 PID 2949 listening on port 9000 | E03 | Socket-to-process correlation |
| PID 2950 on port 8080 | E04 | Listener observed |
| PID 3015 stdout to /tmp/output.txt | E05 | File descriptor evidence; contents unknown |
| SSH connection SYN_SENT | E06–E07 | Attempt, not established authentication |
| History removal command | E08-A | Context consistent with T1070.003; deletion success unknown |

```bash
python3 /root/tools/volatility3/vol.py -q -f /var/dumps/forensic.lime linux.sockstat
python3 /root/tools/volatility3/vol.py -q -f /var/dumps/forensic.lime linux.pslist
python3 /root/tools/volatility3/vol.py -q -f /var/dumps/forensic.lime linux.lsof
```
The important technique is correlation across plugins, not treating each output in isolation. Credentials remain redacted.

## Defensive implications

Memory evidence is point-in-time and may be incomplete; corroborate findings with persistent host logs and disk artefacts.

## Limitations

Original image unavailable; fourteen visible lesson questions and fourteen unique quiz questions; related challenge not investigated.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
