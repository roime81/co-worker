# Development roadmap — M00–M11

Target: GitHub-only release `co-worker-v1.0-prod` on 22 January 2027 (Malaysia time), an aggressive provisional engineering target, not a commitment of continuous work or a production deployment. No live customer pilot, production hosting, certification, SLA acceptance or operational sign-off is required for this repository release. Keep the complete functional scope and automated verification; distinguish mock, CI, local integration and actual GPU/provider/offline tests. External environment-dependent checks must be explicitly recorded as pending, never passed by assumption. Do not distribute artifacts without verified rights or publish known critical/high security defects. M07 security controls begin at M00/M01; audit starts in M01.

## M00 — Architecture and product baseline
**Target:** 9–10 Dec 2026

Document scope, ADRs, threat model, trust boundaries, license inventory, data classification, acceptance matrix and release governance. Verify model artifact and commercial-use terms before distribution.

**Exit gate:** Architecture reviewed; model/license risks recorded; roadmap and issues committed; no runtime claims.

## M01 — Platform foundation
**Target:** 11–14 Dec 2026

Scaffold FastAPI, authenticated Gradio, PostgreSQL migrations, Docker Compose, configuration schema, health checks, CI lint/unit/integration tests and development fixtures.

**Exit gate:** Fresh install via Compose; authenticated UI and API health; CI green; no embedded secrets.

## M02 — Model gateway and Trimorious
**Target:** 15–18 Dec 2026

Implement local HF Transformers inference with pinned revision, checksum, tokenizer/chat template validation; OpenAI, Gemini, Claude and compatible endpoints; tenant keys, quotas, timeouts, streaming and explicit fallback policies.

**Exit gate:** Local real inference and provider contract tests pass; no silent cloud fallback; model rights and available runtime evidence documented; actual GPU/provider validation tracked separately if credentials or hardware are unavailable.

## M03 — Agent workforce and durable execution
**Target:** 19–23 Dec 2026

Agent registry, role/persona/model/tools, team hierarchy, multi-agent orchestration, durable tasks/checkpoints, scheduling, bounded loops, cancellation, retries, approval handoffs and recovery.

**Exit gate:** Restart/resume tested; two agents collaborate with traceable handoffs; cost/time limits enforced.

## M04 — Employee and moderator workspace
**Target:** 24–27 Dec 2026

Gradio login/workspaces, direct and group chat, @mentions, attachments, task board, agent management, moderator queue, approve/reject, stop and escalation; accessible responsive design.

**Exit gate:** Employee/moderator role journeys and negative authorization E2E tests pass.

## M05 — REST API, MCP and enterprise channels
**Target:** 28 Dec 2026–3 Jan 2027

Versioned REST/OpenAPI; MCP client and server with scoped tools; Slack and Gmail adapters with OAuth, webhook verification, idempotency and outbound approval; pluggable local chat connector.

**Exit gate:** Contract and scoped tool tests; block unauthorized tool/egress actions. Real vendor sandbox tests when credentials exist; otherwise record pending.

## M06 — Enterprise knowledge and data governance
**Target:** 4–6 Jan 2027

Tenant-scoped document ingestion, malware screening, RAG/pgvector, citations, retention, deletion, PII handling, access-aware retrieval and data provenance.

**Exit gate:** Cross-tenant retrieval denied; citation tests and retention/deletion verified.

## M07 — Identity, cryptography and security hardening
**Target:** 7–11 Jan 2027

OIDC/SSO, MFA via IdP, RBAC/ABAC, tenant isolation, service identity, TLS, KMS-backed envelope encryption, key rotation, secrets, sandboxed tools, prompt injection/SSRF defenses and supply-chain scanning.

**Exit gate:** Negative security suite, rotation and restore test; no unmitigated critical/high findings; independent security review planned.

## M08 — Audit, observability and operations
**Target:** 12–13 Jan 2027

Append-only audit events with hash chain and external immutable retention where available; redaction; identity, model/version, prompts policy, tool calls, approvals, changes; traces/metrics, cost accounting, SIEM export.

**Exit gate:** Tamper detection, audit completeness, redaction, alerting and export verified.

## M09 — Offline and air-gap deployment
**Target:** 14–17 Jan 2027

Offline model and image bundle, signed manifests/SBOM, local identity/LLM/embeddings/storage, offline upgrade and rollback, deny all egress, no telemetry/downloads; disable Gmail/Slack/cloud APIs.

**Exit gate:** Offline package and automated deny-egress integration tests; actual isolated-network install, packet capture, restore and upgrade evidence when facilities exist, otherwise documented pending validation.

## M10 — Distribution packaging and release candidate
**Target:** 18–20 Jan 2027

License/dependency review, deployment profiles, customer admin, usage metering, signed images where available, backup/DR scripts, install/upgrade runbooks, support documentation and release candidate tests. Customer pilot deferred.

**Exit gate:** Reproducible installation package, license decisions, CI evidence and documented operational limitations. No customer pilot required.

## M11 — GitHub release co-worker-v1.0-prod
**Target:** 21–22 Jan 2027

Automated regression, security scanning, available performance/fault tests, release notes, checksums/SBOM, versioned source and installation files, CI evidence, known limitations and deferred production-validation checklist. Publish GitHub tag/release `co-worker-v1.0-prod` only after repository release gates. Independent penetration testing and live operations deferred to production readiness.

**Exit gate:** Publish GitHub release only after required repository CI, reviewed acceptance matrix, license clearance for distributed artifacts, no known unresolved critical/high risks and explicit limitations. Release name is not proof of production readiness; no deployment or production GA claim.
