# Network Security

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report separates SNMP protocol/version evidence, FTP brute-force investigation and networking theory. SNMPv1 observed in the capture is distinct from SNMPv3 as the newer protocol.

## Evidence and scope

Screenshots of SNMP and FTP captures. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Filter by protocol; inspect packet fields and conversation endpoints; distinguish authentication attempts from successful sessions; record frame references.

## Analysis and evidence

| Investigation | Evidence reported | Interpretation |
|---|---|---|
| SNMP | 192.168.216.131; version 1; Ubuntu string | Protocol evidence differs from current recommended version |
| FTP | Destination 192.168.56.101; account bro | Repeated authentication attempts |
| FTP count | 30 displayed PASS packets | Packet count, not necessarily distinct guesses or successful logins |

Use protocol-specific Wireshark filters, then correlate request and reply codes. The original captures are not available, so packet counts cannot be independently reproduced. Credentials are intentionally omitted.

## Defensive implications

Prefer protected management protocols and encrypted authentication; investigate repeated FTP failures alongside server logs.

## Limitations

Fifteen screenshots; original PCAP files unavailable; platform submissions are not all verified.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
