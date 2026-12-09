# M00 governance baseline — 10 December 2026

Status: proposed for review; controls below are requirements, not implemented capabilities. Applies to GitHub-only release co-worker-v1.0-prod.

## Architecture decisions (proposed)
- ADR-001: FastAPI owns authorization and resource access; Gradio is a client, never the security boundary. OIDC issuer, audience, expiry and signature validation; tenant membership resolved server-side. Reject unknown identities. No shared default password.
- ADR-002: PostgreSQL is durable source of truth; migrations versioned and tested on clean and upgraded databases. Tenant IDs on all owned records; scoped queries and defense-in-depth row policies. Queue is not authoritative. Restore and restart tests required.
- ADR-003: Model gateway separates local inference and explicitly authorized external providers. Pin model revisions and verify checksums; remote code disabled by default. No implicit fallback. Local-only mode rejects external requests before network access.
- ADR-004: Agents operate with scoped identities, bounded budgets and durable checkpoints. Tool writes require approval bound to exact parameters and identity; idempotency prevents duplicate writes. Treat retrieved content as untrusted data.
- ADR-005: Secrets external to repository, prompts and logs; TLS and envelope encryption with key versioning and rotation. Audit metadata by default; hash chain plus independent anchor, not a claim of immutability.
- ADR-006: Air gap uses local identity, inference, storage and registry; deny egress at network and application layers, disable telemetry and downloads. Signed manifest and verified offline dependencies; no cloud connectors or public share links.
- ADR-007: Release is source and cleared artifacts only; no deployment, certification or customer acceptance implied. No known unresolved critical/high defects or unlicensed bundled artifacts.

## Trust boundaries and threat register
All residual risks below remain open until evidence is reviewed. Severity is provisional design impact, not a discovered vulnerability rating.

| ID | Boundary / threat | Required control | Verification / owner milestone |
|---|---|---|---|
| T01 | Browser/API: identity spoofing, session theft | Validated OIDC, secure cookies, CSRF protection, no trusted client role headers | Expired/wrong audience/token and CSRF denial; M01/M07 |
| T02 | API/database: cross-tenant access | Server-side membership, scoped queries, row policies | Two-tenant negative tests including attachments and audit; M01/M06/M07 |
| T03 | Model/tool: prompt injection, confused deputy | Untrusted content, scoped tools, exact-action approval | Adversarial tool calls denied, replay rejected; M03/M05 |
| T04 | Gateway/network: SSRF, data exfiltration | Allowlist, DNS/IP validation, redirect controls, deny egress | Private/link-local and redirect denial, packet capture; M05/M09 |
| T05 | Secrets/logs: credential disclosure | Secret manager, redaction, encryption and rotation | Canary secret absent from logs/prompts; rotation/restore; M07/M08 |
| T06 | Artifact/runtime: malicious dependency or model | Lockfiles, hashes, signatures, SBOM, no arbitrary remote code | Scan, tampered artifact rejected; M02/M10 |
| T07 | Agent/queue: resource exhaustion or repeated writes | Quotas, deadlines, cancellation, idempotency | Load, restart and duplicate delivery tests; M03 |
| T08 | Audit/store: alteration or deletion | Restricted writers, hash chain, external anchor | Tamper and deletion detection; M08 |
| T09 | Offline boundary: hidden external dependency | Local-only services, deny egress, offline manifest | Isolated install, upgrade, restore, packet capture; M09 |
| T10 | Backup/admin: privileged misuse or data loss | Least privilege, encrypted backups, tested recovery | Restore and access denial; M07/M10 |

## Data classification
| Class | Examples | Processing rule |
|---|---|---|
| Public | Approved documentation | External processing only by explicit policy |
| Internal | Workflows, operational metadata | Local default; approved external destination only |
| Confidential | Employee records, proprietary documents | Local only by default; explicit owner and policy approval for any exception |
| Restricted | Credentials, regulated records, customer secrets | No external inference; credentials never enter prompts; least privilege and encrypted storage |

Unknown classification defaults to restricted. Derived embeddings, caches, exports and backups inherit source sensitivity. Retention and deletion must cover derived copies; audit retention exceptions require documented policy.

## License and distribution inventory
No license clearance is asserted. Main baseline pyproject declares FastAPI, Uvicorn, setuptools, pytest, httpx and Ruff with version ranges; Docker uses python:3.12-slim; CI uses checkout and setup-python v4/v5. Exact resolved versions, transitive licenses, image digest and notices remain pending. LICENSE path returned 404; do not infer a source distribution grant from public visibility.

| Component | Status / action |
|---|---|
| CO-WORKER source | License decision pending; no commercial distribution claim |
| Trimorious Research 4B v2.1 | Model revision, upstream weights, tokenizer, dataset provenance and commercial redistribution terms pending; exclude weights from bundles |
| Python image and current dependencies | Resolve versions/digests, collect licenses/notices, scan and generate SBOM before distribution |
| Gradio, PostgreSQL, pgvector, Valkey, Keycloak, LangGraph, Transformers | Proposed, not installed in baseline; review exact versions and transitive terms before adoption |
| OpenAI, Gemini, Claude, Slack, Gmail | Optional customer-owned credentials; review provider terms and data processing; no keys or vendor artifacts bundled |

## Evidence and release register
Baseline inspected: 22aed0b405e44a9b8911f6b8ea589fd24bbd2a30; [CI run 48217926504](https://github.com/roime81/co-worker/actions/runs/48217926504) reported success for lint, unit tests and Compose configuration/build workflow. This does not verify authenticated UI, database, inference or offline operation.

M00: governance draft implemented-unverified; review and license decisions pending. M01: health scaffold only; authenticated UI, database, migrations and identity pending. M02–M11: planned. Record each subsequent commit, run URL, observed result and limitations in issue evidence before closing gates.

Pending external validation: actual GPU inference, real vendor credentials/sandbox tests, isolated-network installation and packet capture, independent production security and operational testing. No live deployment or spending authorized. Repository release must exclude unlicensed bundles and unresolved critical/high findings; production validation remains separate.
