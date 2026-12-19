# MATRIX Federation & Chatbot Architecture

## Objective

Turn MATRIX into a modular collaboration environment where specialist chatbots, external model providers and independent creative studios can cooperate through explicit, auditable workflows. This document describes the integration target; it does not claim that external accounts or runtimes are already connected.

## Integration strategy

Use a provider-neutral application contract and keep orchestration separate from model vendors:

- **MATRIX Core**: user interface, projects, task queue, permissions and event stream.
- **Orchestrator**: deterministic workflow graph, retries, deadlines, cancellation and human approval.
- **Specialist agents**: research, architecture, software engineering, cyber safety, product/design, audio, image, video and quality review.
- **Provider adapters**: OpenAI, Anthropic Claude, Google Gemini, Mistral, Perplexity, Cohere, Groq and local Ollama-compatible endpoints.
- **Inter-agent protocol**: MCP for tool access; A2A-compatible agent discovery and task exchange when remote agent services support it.
- **Artifact store**: versioned briefs, code, images, audio, video and review reports. Never store provider secrets in browser storage.
- **Observability**: correlation IDs, per-agent status, duration, provider/model, token/cost metadata when available, redacted errors and trace export.

## Framework alternatives

| Option | Role in the architecture | When to choose |
|---|---|---|
| Microsoft Agent Framework | Unified agents, workflows, sessions, middleware and integrations | Enterprise .NET/Python workflows and mixed provider environments |
| LangGraph | Explicit stateful graph orchestration, branching, checkpoints and human review | Fine-grained control over long-running or cyclic workflows |
| Google ADK | Composable agents, workflow agents and Gemini ecosystem integrations | Gemini-first projects or A2A/MCP-oriented agent systems |
| OpenAI Agents SDK | Lightweight agents, handoffs, tools and guardrails | Simple code-first agent handoffs and OpenAI-centric deployments |
| Amazon Bedrock AgentCore | Managed runtime, identity, sessions, memory and gateway | Managed deployment with AWS operations and provider flexibility |
| CrewAI | Role-based agent teams and flows | Fast experiments with role-oriented collaboration |
| Ollama | Local model runtime | Private/offline development where local hardware is sufficient |

Do not combine every framework in the production runtime. Select one primary orchestrator after a proof of concept; keep provider adapters portable.

## Chatbot catalogue

Each chatbot has a stable role and bounded permissions:

1. **NOVA** — user-facing help and task intake.
2. **Researcher** — source discovery and evidence extraction; must attach source URLs.
3. **Architect** — system design, interfaces, failure modes and cost estimates.
4. **Engineer** — code changes in an isolated branch; no production deployment authority by default.
5. **Security reviewer** — threat modelling, dependency and privacy review.
6. **Creative director** — briefs for visual, audio and video work.
7. **Media specialist** — produces or transforms media only through explicitly connected tools.
8. **QA critic** — independent tests, contradiction checks and acceptance criteria.
9. **Supervisor** — compares agent outputs, flags disagreements and requests human decisions.

## Collaboration lifecycle

1. User submits a goal and chooses the data-sharing boundary.
2. Core classifies the request and creates a task ID.
3. Orchestrator decomposes it into typed subtasks and assigns least-privilege agents.
4. Independent agents run in parallel only where dependencies permit.
5. Results return as structured artifacts with provenance, provider identity and status.
6. A critic checks consistency, sources, tests and safety.
7. Supervisor produces a synthesis that distinguishes verified facts, hypotheses and unresolved items.
8. Human approval is required before external publication, spending, account changes, deployment or irreversible actions.
9. Artifacts are versioned; task events are retained according to a configurable privacy policy.

## API surface

Current gateway endpoints:
- `GET /health`
- `GET /v1/capabilities`
- `POST /v1/orchestrate`
- `POST /v1/search`
- `POST /v1/chat` — request-scoped specialist chatbot; history is supplied by the caller and is not persisted server-side.

The current `/v1/chat` route is a basic chatbot transport, not a persistent multi-user chat product. The gateway is not deployed by GitHub Pages. It requires a private HTTPS host, server-side provider credentials, an access-token strategy, quotas and monitoring.

## Real-time collaboration

“Real time” means event-driven updates while a task is running, not agents editing the same production file simultaneously. The target transport is Server-Sent Events or WebSockets with:
- task and correlation IDs;
- events such as `task.created`, `agent.started`, `agent.progress`, `artifact.created`, `agent.failed`, `review.completed` and `task.completed`;
- reconnectable event cursors;
- cancellation and timeout;
- explicit conflict resolution for shared artifacts.

A durable queue and database are required for work that must survive restarts. GitHub Actions is useful for CI and scheduled jobs, not a permanent 24/7 agent runtime.

## Safety and privacy requirements

- Provider credentials exist only in server-side secret storage.
- Do not send private URLs, files, camera feeds, voice or personal data to external providers without a clear purpose, consent and data-retention disclosure.
- Camera and microphone access remains off until the user explicitly authorizes it. No covert recording or unattended surveillance.
- Agents receive scoped tools. Read-only research cannot deploy code; code agents cannot access secrets; deployment requires human approval.
- Validate structured outputs, cap input/output sizes, enforce timeouts and rate limits, and redact secrets from logs.
- Do not treat model consensus as proof. Verify critical claims against primary sources and tests.
- Clearly label disconnected, simulated, local and live provider states.

## Delivery sequence

### Phase 1 — Foundation
- Repair CI and preserve a clean main branch.
- Add a request-scoped chatbot endpoint and typed provider contract.
- Document provider setup and safe secret handling.

### Phase 2 — User-facing chat
- Add chatbot panels to MATRIX and SENTINEL.
- Add conversation export/delete, provider selection, usage disclosure and connection diagnostics.
- Keep local fallback clearly labelled as local rules, not an AI model.

### Phase 3 — Real orchestration
- Select one primary framework after a small comparative benchmark.
- Add durable task state, queue, event streaming, checkpoints and cancellation.
- Add independent review and human approval gates.

### Phase 4 — Creative tools
- Connect media-generation providers through adapters with job status, cost limits and artifact provenance.
- Add rendering/transcoding workers; keep camera preview separate from any upload path.

### Phase 5 — Operations
- Deploy backend and workers to a controlled host.
- Add monitoring, backups, incident response, privacy controls, provider outage handling and load tests.
- Publish only after security and functional acceptance tests pass.

## Acceptance criteria

- No UI claims a provider is connected unless a live server capability check confirms configuration.
- A task shows each agent's actual state and failure reason.
- Partial failures remain visible; no silent provider fallback.
- Chat history is either explicitly local or explicitly persisted with user controls.
- Every generated artifact records the responsible tool/provider and timestamp.
- Destructive or externally visible actions require human approval.
- CI, API tests, accessibility checks and privacy tests pass before release.

## External references

- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/)
- [Microsoft Foundry agent orchestration guidance](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/sdk-overview)
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
- [Google Agent Development Kit](https://google.github.io/adk-docs/)
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
- [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [Agent2Agent protocol](https://a2a-protocol.org/)
