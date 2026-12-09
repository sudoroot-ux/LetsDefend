# Network Packet Analysis

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Original training PDF; source identity preserved

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report records an initial unsuccessful filter, frame 2580 and stream 28, then a decoded HTTP view; it also examines Kerberos traffic and a service principal.

## Evidence and scope

Wireshark, tcpdump and NetworkMiner screenshots. The [original illustrated report](report.pdf) contains the detailed screenshots and evidence references. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Start with protocol and endpoint discovery; refine display filters; follow the appropriate decoded stream; correlate packet fields with extracted artefacts.

## Analysis and evidence

| Stage | Evidence | Outcome |
|---|---|---|
| Initial filter | E02–E03 | Mistyped expression and no matches |
| Packet identification | E04 | Frame 2580 and HTTP-related layers |
| TCP stream | E05–E06 | Encrypted bytes were not a readable request |
| HTTP stream | E07–E08 | Decoded application view; credential redacted |
| Kerberos | E09–E10 | UDP/88 and matching service principal |

The pivot from TCP to decoded HTTP was the key investigative decision. Preserve frame and stream identifiers so another analyst can reproduce the reasoning when the capture is available. Do not publish recovered authentication secrets.

## Defensive implications

Raw TCP data and decoded application views are not interchangeable; protect credentials in any public evidence.

## Limitations

Seven visible lesson questions and eleven distinct quiz questions; capture files and final score unavailable.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
