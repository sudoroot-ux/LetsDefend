# Detecting Advanced Web Attacks

> Independent LetsDefend training | Kadir Oruç | Technical lab analysis

**PDF edition:** Sanitised public defensive PDF; original source retained

[Open PDF report](report.pdf) · [Lab index](../../README.md) · [Evidence inventory](../../../docs/evidence-inventory.md)

**Contents:** [Executive summary](#executive-summary) · [Evidence and scope](#evidence-and-scope) · [Methodology](#methodology) · [Analysis and evidence](#analysis-and-evidence) · [Defensive implications](#defensive-implications) · [Limitations](#limitations)

## Executive summary

The report documents attempted SSTI, expression language injection, CRLF injection, SSRF and NoSQL injection; successful exploitation is unconfirmed.

## Evidence and scope

Five access-log investigations represented by learner screenshots and lesson excerpts. The original 22-page illustrated report is preserved in the source archive; its Git blob identity was verified. The [public PDF edition](report.pdf) is a sanitised defensive synthesis, not a byte-identical copy of the raw report. This is a retrospective synthesis, not a newly executed investigation.

## Methodology

Identify file format and line count, search decoded indicators, correlate source and time, and inspect individual requests before drawing conclusions.

## Analysis and evidence

| Investigation | Reported observation | Confidence boundary |
|---|---|---|
| SSTI | 35 encoded-brace indicator matches reported | File access not established |
| Expression Language Injection | 17 suspicious requests inferred from 18 parameter requests | Command execution unconfirmed |
| CRLF / HTTP header injection | Five indicators; first observed request 28 Oct 2015 12:08:59 UTC | Platform rejected timestamp answer; format unresolved |
| SSRF | Suspicious reference to cloud metadata and identity resources | HTTP 200 does not establish credential disclosure |
| NoSQL injection | Eight operator matches; 24 target requests provisional | Count and effect unconfirmed |

The five original log files were not supplied; report figures and lesson excerpts are the source. The key investigative pattern was decoding and grouping indicators, then inspecting individual requests rather than treating every match as a successful exploit.

## Defensive implications

A suspicious request or HTTP status does not establish successful exploitation. Correlate application logs and response content.

## Limitations

Original log files unavailable; hash comparisons not shown; 15 visible questions; timestamp grading unresolved.

Proposed validation or remediation is not represented as completed work. Raw datasets and credentials are not distributed here.

[Back to lab index](../../README.md) · [Repository index](../../../README.md)
