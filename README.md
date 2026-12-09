# CO-WORKER
**Private Agentic AI Ecosystem** — Human employees. AI workforce. One secure ecosystem.

Status: planning baseline only (9 December 2026). No implemented runtime or commercial readiness is claimed. See [development roadmap](docs/ROADMAP.md) and [architecture](docs/ARCHITECTURE.md).

## Scope
Self-hosted, model-agnostic AI workforce with employees, moderators, agents, internal chat and optional Slack/Gmail, API and MCP. Reference local model: [Trimorious Research 4B v2.1](https://huggingface.co/roime81/trimorious-research-4B-v2.1) (artifact and commercial license pending verification). Optional customer-owned OpenAI, Claude and Gemini API keys. Gradio is the initial workspace; FastAPI is the application boundary. GitHub is source/CI; Hugging Face hosts model artifacts and optional demos, not private production data by default.

## Deployment profiles
- Connected private: local inference, approved enterprise connectors and optional external providers.
- Restricted hybrid: local by default; allowlisted outbound routes, classification checks and explicit policy.
- Air-gapped: local models and services only, signed offline artifacts, no external APIs or telemetry.

Commercial terms, model redistribution rights and repository security verification are GitHub release gates; independent production review is a separate subsequent gate. Never commit API keys or customer data. Repository is public; proprietary/customer-specific deployment configurations remain separate.

## Release approach
M00–M11 tracked as GitHub issues. Target GitHub tag and release: `co-worker-v1.0-prod`, 22 January 2027 (provisional). This is a repository engineering release, not live production deployment, certification or customer acceptance. Required CI and repository security gates must pass; unavailable real GPU/provider/air-gap environment checks are recorded as pending, never claimed passed. Production validation and rollout are separate.
