# Offline web indicator triage

AI-assisted reference implementation added during portfolio restructuring. It demonstrates a reproducible workflow on synthetic request targets, not a completed independent learner project or a production detector.

## Run

```bash
python3 -m unittest -v
```

Six synthetic unit tests passed in the review environment: benign input, encoded script marker, template expression, CRLF, combined markers and a benign documentation false positive.

The detector decodes URL encoding once and identifies candidate indicators. It can miss nested encoding, application-specific parsing and other payload variations. A match is not proof of malicious intent or successful exploitation. The documentation test deliberately demonstrates a false positive. Correlate with HTTP context, application telemetry and response evidence.

## Next validation

Review the code, add independently collected benign fixtures, measure false positives, and document tuning decisions before use in any operational setting.
