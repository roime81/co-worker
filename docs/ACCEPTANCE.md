# Release acceptance — co-worker-v1.0-prod

Target: 22 January 2027 (provisional). GitHub release only; no live production deployment.

| Gate | Evidence required |
|---|---|
| M00 | ADRs, threat model, licensing inventory and acceptance criteria reviewed |
| M01 | Reproducible Compose installation, authenticated UI/API, migrations and CI |
| M02 | Local model loader with pinned revision, provider contract tests, no implicit external fallback |
| M03 | Durable agent state, restart/resume, bounded execution, approval and cancellation |
| M04 | Employee and moderator end-to-end flows, authorization denial tests |
| M05 | REST and MCP contract tests, scoped tools, connector authorization and approvals |
| M06 | Tenant-aware retrieval, provenance, retention and deletion tests |
| M07 | Identity and isolation tests, encrypted secrets, rotation, threat mitigation and scanning |
| M08 | Redacted audit events, tamper detection, metrics and export |
| M09 | Offline artifacts, deny-egress configuration and isolation tests |
| M10 | Versioned packaging, license clearance, SBOM, install and recovery documentation |
| M11 | Passing required repository CI, release notes, known limitations and approved distribution rights |

Record each gate with commit SHA, test command/run URL, observed result and limitations. Statuses: planned, implemented-unverified, verified, blocked. Mock tests never constitute live provider or GPU verification. Actual isolated-network, GPU and vendor tests unavailable at release must be explicitly listed as pending; no unsupported air-gap or production claims. No release with known unresolved critical/high security findings or unverified redistribution rights for bundled artifacts. No customer data or credentials in GitHub.

## Threat baseline
Tenant escape: server-side authorization on every resource. Prompt injection: untrusted content, scoped tools and approval for writes. SSRF/exfiltration: deny-by-default outbound policy and validated destinations. Secret exposure: external secret storage, redacted logs and no secrets in prompts. Supply chain: pinned dependencies, model checksums, signed artifacts and SBOM. Resource abuse: quotas, deadlines, bounded loops and cancellation. Audit tampering: chained records with external anchoring and restricted writers. Offline mode: no external providers, telemetry, public share links or implicit downloads.

## Evidence register
M00 acceptance baseline drafted; review and model licensing pending. M01–M11 planned.
