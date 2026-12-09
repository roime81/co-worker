# CO-WORKER
**Private Agentic AI Ecosystem** — Human employees. AI workforce. One secure ecosystem.

Status: planning baseline only (9 December 2026). No implemented runtime or commercial readiness is claimed. See [development roadmap](docs/ROADMAP.md) and [architecture](docs/ARCHITECTURE.md).

## Scope
Self-hosted, model-agnostic AI workforce with employees, moderators, agents, internal chat and optional Slack/Gmail, API and MCP. Reference local model: [Trimorious Research 4B v2.1](https://huggingface.co/roime81/trimorious-research-4B-v2.1) (artifact and commercial license pending verification). Optional customer-owned OpenAI, Claude and Gemini API keys. Gradio is the initial workspace; FastAPI is the application boundary. GitHub is source/CI; Hugging Face hosts model artifacts and optional demos, not private production data by default.

## Deployment profiles
- Connected private: local inference, approved enterprise connectors and optional external providers.
- Restricted hybrid: local by default; allowlisted outbound routes, classification checks and explicit policy.
- Air-gapped: local models and services only, signed offline artifacts, no external APIs or telemetry.

Commercial terms, model redistribution rights, security verification and independent review are release gates. Never commit API keys or customer data. Repository is public; proprietary/customer-specific deployment configurations remain separate.

## Release approach
M00–M11 tracked as GitHub issues; milestone dates are provisional planning targets, dependent on engineering capacity, GPU access and customer/security reviews. Every milestone requires test evidence and approval before closure.
