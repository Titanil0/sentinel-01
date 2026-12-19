# Security policy — SENTINEL-01

## Scope and current status
SENTINEL-01 is currently a static educational web prototype. It performs local URL heuristics only. It does not query threat-intelligence feeds, scan devices, block malicious traffic, or provide guaranteed protection.

## Reporting a suspected vulnerability
Do not include passwords, MFA codes, recovery keys, private URLs, personal data, or production secrets in a public issue.
Until a dedicated private reporting channel is published, do not submit sensitive exploit details publicly. The project maintainer should configure a private vulnerability reporting channel in the repository's GitHub security settings before inviting external security reports.

## Responsible handling
- Confirm the affected version and provide a minimal reproducible description without secrets.
- Do not access, alter, or exfiltrate other people's data.
- Do not perform denial-of-service, social engineering, or destructive testing.
- The project should acknowledge reports, assess impact, remediate, and publish an advisory when appropriate.

## Security promises
No release should be described as independently audited or production-secure unless evidence for that claim exists. The local URL heuristic result is not a safety certification.
