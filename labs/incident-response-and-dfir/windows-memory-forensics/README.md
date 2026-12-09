# Windows Memory Forensics

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report identifies mysqld.exe listening on port 13306, nmap.exe command-line evidence, ncat.exe associated with a remote endpoint, and credential-access artefacts. Authentication secrets remain redacted.

## Evidence and scope

fr01.mem screenshots; Volatility 3 Framework 2.5.2. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Identify image and OS; enumerate network sockets and processes; correlate PID and command line; examine authentication artefacts and YARA matches.

## Analysis and evidence

| Observation | Evidence | Interpretation |
|---|---|---|
| Windows build 17763, system time 2024-04-12 15:58:06 | E02–E03 | Image context |
| mysqld.exe PID 6912 listening on 13306 | E04 | Listener alone is not malicious |
| nmap.exe PID 4504; 172.16.8.0/22 in command line | E05 | Consistent with network service discovery (T1046) |
| ncat.exe PID 7968; remote endpoint in command line | E05-A | Connection state unavailable |
| Authentication artefacts | E07–E08 | Sensitive material masked; do not republish secrets |

```powershell
python.exe .\vol.py -f ..\fr01.mem windows.info
python.exe .\vol.py -q -f ..\fr01.mem windows.netscan
python.exe .\vol.py -q -f ..\fr01.mem windows.cmdline
```
Correlate process IDs and socket state before asserting communication. Do not infer a full attack timeline from a single memory image.

## Defensive implications

Process presence or command-line text alone does not establish successful execution or external communication; corroborate with endpoint and network logs.

## Limitations

Original memory image unavailable; no independent acquisition or integrity hash; final score unavailable.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
