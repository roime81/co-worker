# Development roadmap — M00–M11

Provisional targets, Malaysia time. One small engineering team; actual dates depend on capacity, GPU access, vendor sandbox credentials, security review and pilot feedback. Do not mark a gate complete without artifacts/test evidence. M07 security controls begin at M00/M01 and are hardened in M07; audit instrumentation starts in M01. M00 planning is partial pending review.

## M00 — Architecture and product baseline
**Target:** 9–11 Dec 2026

Document scope, ADRs, threat model, trust boundaries, license inventory, data classification, acceptance matrix and release governance. Verify model artifact and commercial-use terms before distribution.

**Exit gate:** Architecture reviewed; model/license risks recorded; roadmap and issues committed; no runtime claims.

## M01 — Platform foundation
**Target:** 12–18 Dec 2026

Scaffold FastAPI, authenticated Gradio, PostgreSQL migrations, Docker Compose, configuration schema, health checks, CI lint/unit/integration tests and development fixtures.

**Exit gate:** Fresh install via Compose; authenticated UI and API health; CI green; no embedded secrets.

## M02 — Model gateway and Trimorious
**Target:** 19–25 Dec 2026

Implement local HF Transformers inference with pinned revision, checksum, tokenizer/chat template validation; OpenAI, Gemini, Claude and compatible endpoints; tenant keys, quotas, timeouts, streaming and explicit fallback policies.

**Exit gate:** Local real inference and provider contract tests pass; no silent cloud fallback; GPU/load and license evidence documented.

## M03 — Agent workforce and durable execution
**Target:** 26 Dec 2026–8 Jan 2027

Agent registry, role/persona/model/tools, team hierarchy, multi-agent orchestration, durable tasks/checkpoints, scheduling, bounded loops, cancellation, retries, approval handoffs and recovery.

**Exit gate:** Restart/resume tested; two agents collaborate with traceable handoffs; cost/time limits enforced.

## M04 — Employee and moderator workspace
**Target:** 9–15 Jan 2027

Gradio login/workspaces, direct and group chat, @mentions, attachments, task board, agent management, moderator queue, approve/reject, stop and escalation; accessible responsive design.

**Exit gate:** Employee/moderator role journeys and negative authorization E2E tests pass.

## M05 — REST API, MCP and enterprise channels
**Target:** 16–29 Jan 2027

Versioned REST/OpenAPI; MCP client and server with scoped tools; Slack and Gmail adapters with OAuth, webhook verification, idempotency and outbound approval; pluggable local chat connector.

**Exit gate:** Contract tests, scoped tool calls and real sandbox connector E2E; block unauthorized tool/egress actions.

## M06 — Enterprise knowledge and data governance
**Target:** 30 Jan–5 Feb 2027

Tenant-scoped document ingestion, malware screening, RAG/pgvector, citations, retention, deletion, PII handling, access-aware retrieval and data provenance.

**Exit gate:** Cross-tenant retrieval denied; citation tests and retention/deletion verified.

## M07 — Identity, cryptography and security hardening
**Target:** 6–19 Feb 2027

OIDC/SSO, MFA via IdP, RBAC/ABAC, tenant isolation, service identity, TLS, KMS-backed envelope encryption, key rotation, secrets, sandboxed tools, prompt injection/SSRF defenses and supply-chain scanning.

**Exit gate:** Negative security suite, rotation and restore test; no unmitigated critical/high findings; independent security review planned.

## M08 — Audit, observability and operations
**Target:** 20–26 Feb 2027

Append-only audit events with hash chain and external immutable retention where available; redaction; identity, model/version, prompts policy, tool calls, approvals, changes; traces/metrics, cost accounting, SIEM export.

**Exit gate:** Tamper detection, audit completeness, redaction, alerting and export verified.

## M09 — Offline and air-gap deployment
**Target:** 27 Feb–12 Mar 2027

Offline model and image bundle, signed manifests/SBOM, local identity/LLM/embeddings/storage, offline upgrade and rollback, deny all egress, no telemetry/downloads; disable Gmail/Slack/cloud APIs.

**Exit gate:** Fresh install and agent task on isolated network with no DNS/internet; packet capture confirms no attempted external traffic; restore and upgrade pass.

## M10 — Commercial packaging and pilot
**Target:** 13–26 Mar 2027

License/dependency review, deployment profiles, customer admin, usage metering, signed images, backup/DR, upgrade runbooks, support/SLA documentation, pilot deployment and user acceptance.

**Exit gate:** Customer pilot signed off; benchmark and security review evidence; commercial license decisions and operational readiness approved.

## M11 — GA release and lifecycle
**Target:** 27 Mar–9 Apr 2027

Performance and fault testing, penetration test/remediation, compliance gap review, release artifacts, support ownership, incident response, patch cadence and rollback rehearsal.

**Exit gate:** Release v1.0 only after approved acceptance matrix, verified evidence and no unresolved critical/high risks.
