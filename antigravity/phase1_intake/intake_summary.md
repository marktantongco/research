# Phase 1 — Intake

## Topic
The user wants a Linux-side agent stack that behaves like Google Antigravity: unlimited free token throughput via provider/quota routing, plus top-tier + rising/trending repos whose *unique* capabilities merge, adapt, or adopt into one coherent system.

## Constraints from the request
- Linux only (CLI/terminal/daemon-first; no macOS-only or GUI-locked tools).
- Mix match of TOP-30 mature repos AND up-and-coming rising/trending repos.
- Emphasis on unique capability, synergy, merge/adopt feasibility — not star count alone.
- Full phase cycle: research → compare → select BASE → strategy → plan (stop) → build.

## Signals used for discovery
Topics: agent-skills, claude-skills, mcp-server, agent-harness, agent-memory, agent-orchestration, agent-eval, context-engineering, agent-runtime, coding-agent.
Free-text: antigravity, unlimited tokens, free tokens, token budget, rate limit bypass, subscription agent, quota, cost router, model router, free tier llm.
Recency gates: pushed:>2026-08-01 / created:>2026-09-01 for the rising set.

## Capability axes (drive Phase 3 scoring)
skill, harness, memory, orchestration, eval/observability, cost/quota routing, linux-native, merge/interop.

## Tooling status
- `gh` CLI authenticated (marktantongco) — GitHub search API live.
- `parallel-cli` 0.9.4 present but **unauthenticated** — deep-research HTTP calls unavailable; substituted with direct GitHub API + README extraction (allowed by skill constraints: substitute and continue).
