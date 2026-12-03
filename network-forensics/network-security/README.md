# Network Security

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

## Executive summary

The report separates SNMP protocol/version evidence, FTP brute-force investigation and networking theory. SNMPv1 observed in the capture is distinct from SNMPv3 as the newer protocol.

## Evidence and scope

Screenshots of SNMP and FTP captures. The [original illustrated report](https://github.com/sudoroot-ux/LetsDefend-Network-Security/blob/main/LetsDefend_Network_Security_Writeup.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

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

[Back to portfolio](../../README.md)
