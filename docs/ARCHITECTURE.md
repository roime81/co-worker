# Architecture baseline
```mermaid
flowchart TD
  H[Employees / moderators] --> U[Gradio workspace / internal chat]
  U --> G[FastAPI gateway / OIDC]
  C[Slack / Gmail - connected only] --> G
  E[REST / MCP clients] --> G
  G --> P[Policy / approval]
  P --> A[Durable agent orchestration]
  A --> R[Model router]
  R --> L[Local Trimorious / local models]
  R --> X[Optional OpenAI / Gemini / Claude]
  A --> T[Scoped MCP / API tools]
  T --> D[Authorized enterprise systems]
  A --> S[PostgreSQL / pgvector / queue]
  G --> Q[Audit / observability]
  P --> Q
  A --> Q
  R --> Q
  T --> Q
```

## Design decisions (proposed)
Python, FastAPI, authenticated Gradio, LangGraph or equivalent durable execution, PostgreSQL/pgvector, Valkey queue, OIDC via Keycloak or customer IdP, Docker Compose then Kubernetes as required. Local Transformers inference first; optimized serving only after compatibility verification. Provider interface supports streaming, timeout, cancellation, quotas and explicit approved fallback; fail closed on policy denial. No hosted HF inference required.

Agent tools are deny-by-default, least privilege, schema validated, isolated and subject to approval for consequential writes. Treat tool results and retrieved documents as untrusted. Use tenant-scoped authorization on every data path, not UI-only checks. OAuth tokens and API keys use a secret manager and never enter model prompts or logs. TLS in transit, envelope encryption at rest with customer-managed keys where feasible; inference host must decrypt data to process it. Do not promise end-to-end secrecy from the model host. Audit metadata by default; sensitive prompt bodies opt-in with retention/access rules. Hash chaining detects tampering when externally anchored; it alone is not immutable storage.

Air gap requires zero external dependency at runtime: local registry, models, embeddings, IdP, database, monitoring, offline dependency bundles with signatures/checksums, explicit deny-egress network rules. Slack, Gmail, cloud models, hosted HF and public Gradio shares disabled. Offline internal chat and local tools remain usable. Connected/hybrid modes explicitly disclose external data processing; do not route restricted records to cloud. No automatic external fallback.

## Verification and release
Threat model includes tenant escapes, prompt injection, unauthorized tool calls, credential leakage, SSRF, supply-chain compromise, data exfiltration and denial of service. Validate model/license, real inference, CI, E2E role journeys, tool approvals, encryption/key rotation, backup/restore, offline installation and no egress, load tests, SBOM and documented limitations for repository release; independent production security review and customer acceptance are subsequent production gates. GitHub release `co-worker-v1.0-prod` does not imply live production readiness. No real GPU/provider verification yet. Public repository contains no secrets or confidential business information. Slack is assumed from the original diagram's "Sleek"; confirm if different.
