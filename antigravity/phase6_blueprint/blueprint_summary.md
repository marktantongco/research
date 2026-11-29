# Blueprint Summary — Antigravity-style unlimited free tokens on Linux

## Result shape
One local gateway path that turns many free tiers into a single always-available endpoint, with compression and enforcement on that same path, a sandboxed runtime under it, fleet orchestration above it, and full traces at the edge. No subscription required; no vendor lock.

## Top 5 repos and why
1. `router-for-me/CLIProxyAPI` (59k, Go, MIT) — hardened multi-account transport, OpenAI/Gemini/Claude/Grok shims. The only entrypoint.
2. `cheaper-inference/OmniRoute` (88.8k, TS, MIT) — **BASE**. 465 free-tier entries / 34 pools, 22 routing strategies, auto-fallback, budget caps.
3. `headroomlabs-ai/headroom` (80.1k, Py, Apache-2.0) — highest-scored repo; compression that preserves anchor lines byte-exact. Sits pre-flight on the spend path.
4. `sandbaseai/sandbase-harness` (642, TS, Apache-2.0) — local-first runtime: sessions, sandbox, credentials, audit, MCP bridge.
5. `openlit/openlit` (3.1k, TS, Apache-2.0) — OTel observability, evals, guardrails, cost, self-hosted.

## Rising picks with unique capability
`sno-ai/sno-station` (usage-limit handoff between harnesses), `getagentseal/codeburn` (spend truth), `Inebrio/Routerly` (explainable routing + budgets), `sandbaseai/sandbase-harness` (sandboxed runtime), `tigerless-labs/agent-memory` (markdown SSOT memory), `SethGammon/Citadel` (repo state + evidence), `AetherAI3/Unlimited-Context-LLM` (billion-token disk pool).

## Numbers
44 repos scored across 15 dims (38 mature-tier incl. 6 anchors, 20 rising). Classification: **8 ADOPT, 13 ADAPT, 21 INVESTIGATE, 2 REJECT**. Exactly 3 improvements targeted: -60% spend per task, p95 failover < 2 s, 100% audited tool calls.

## Next step
Approve the plan in `phase6_blueprint/integration_plan.md`, then R1 starts: CLIProxyAPI listener + OmniRoute decision plane, licence split, injected-429 failover test.

## Caveat
`parallel-cli` is installed but unauthenticated, so this run used the GitHub API directly instead of the Parallel research API. Re-run with `parallel-cli auth` for the freshness pass.
