# Discovery Log

## Sources
- GitHub REST search (`gh api search/repositories`) — authenticated as marktantongco.
- Topic sweep (25/page): agent-skills, claude-skills, mcp-server, agent-harness, agent-memory, agent-orchestration, agent-eval, context-engineering, agent-runtime, coding-agent, all gated `pushed:>2026-09-01`.
- Rising sweep (20/page): created:>2026-09-01 for agent skills / harness / orchestration / memory / eval / context engineering.
- Quota sweep (15/page): antigravity, unlimited tokens, free tokens, token budget, rate limit bypass, subscription agent, quota, cost router, model router, free tier llm.
- README extraction for capability verification.

## Yield
384 unique repos → 220 candidates (relevance >= 3) → 44 selected (30 mature + 20 rising, minus dedupe overlap) → 44 scored.

## Tooling note
`parallel-cli` 0.9.4 present, `authenticated: false`; Parallel API not called. Substituted with direct API + README reads per the skill's substitute-and-continue constraint.
