# Antigravity-on-Linux — Integration Plan

Target: a Linux-native stack where unlimited free token throughput is a *routing* outcome, not a subscription.

## Architecture (one path, five tiers)

```
[client: OpenCode/Claude Code/Codex/Aider]
        |  OpenAI-compatible base URL (127.0.0.1 only)
        v
[T1 TRANSPORT] router-for-me/CLIProxyAPI (Go daemon, systemd --user)
        |  multi-account pools, provider wire formats, Gemini/Claude/Grok shims
        v
[T2 DECISION] cheaper-inference/OmniRoute (BASE)
        |  free-tier catalogue, 22 strategies, auto-fallback, budget caps
        +--> [T2a COMPRESS] headroomlabs-ai/headroom (pre-flight, byte-exact anchors)
        +--> [T2b GUARD]    FailproofAI/failproofai (path/env enforcement)
        v
[T3 RUNTIME] sandbaseai/sandbase-harness (sessions, sandbox, creds, audit, MCP bridge)
        v
[T4 ORCHESTRATION] OrchestratorInc/agent-orchestrator (fleet, branch/CI hygiene)
        v
[T5 EVIDENCE] openlit/openlit (OTel traces, evals, cost) + getagentseal/codeburn (spend)
```

Memory is a *sidecar*, not a tier: tigerless-labs/agent-memory (markdown SSOT + sqlite cache).

## Merge strategy — chosen of three
| strategy | description | verdict |
|--|--|--|
| A. Fork-and-fold | copy all code into one monorepo | **ADOPT** — licences are compatible (MIT+Apache-2.0), one build, one systemd unit |
| B. Sidecar mesh | run each as its own service, wire by HTTP | ADAPT — loses the single chokepoint, 5x health surface |
| C. Plugin-only | install all as agent plugins | REJECT — OmniRoute/CLIProxyAPI are daemons, not plugins |

## Stack strategy — chosen of three
| strategy | verdict |
|--|--|
| Go transport + TS decision plane + Py compression sidecar | **ADOPT** — each in its native runtime, no rewrite |
| All-TypeScript | ADAPT — headroom's HF model + Python perf work is the loss |
| All-Go | REJECT — OmniRoute/headroom rewrite cost too high |

## Change classification (BEFORE -> CHANGE -> AFTER -> VERDICT)
| # | before | change | after | verdict |
|--|--|--|--|--|
| 1 | OmniRoute dashboard-first, own listener | CLIProxyAPI owns the listener; OmniRoute becomes decision-only | one entrypoint | ADOPT |
| 2 | headroom standalone CLI | call as pre-flight hook inside the gateway path | compression on the spend path | ADOPT |
| 3 | free-tier pool list static per release | refresh job + codeburn-fed spend signal | pools refresh, budget-aware | ADAPT |
| 4 | two dashboards | single status page aggregating both | one health surface | ADAPT |
| 5 | per-file licence ambiguity | SPDX header + LICENSES/ split (MIT core, Apache-2.0 tier) | auditable | ADOPT |
| 6 | context-mode ELv2 | plugin-only, never vendored | licence clean | ADOPT |
| 7 | mksglu/context-mode vs headroom overlap | keep headroom as core, context-mode optional plugin | no duplicate compression | ADAPT |
| 8 | Orca + agent-orchestrator overlap | orchestrator only, Orca deferred | fewer moving parts | REJECT Orca |
| 9 | ruflo as harness | superseded by sandbase runtime | defer | INVESTIGATE |
| 10 | AetherAI3 billion-token pool | not on critical path | defer to R3 | INVESTIGATE |

## Conflict priority applied
correctness > security > data integrity > stability > maintainability > compatibility > performance > scalability > simplicity.
Item 1 and 5 win on correctness/auditability over the simplicity of "just run both daemons".

## Exactly three key improvements (metrics)
1. **Spend per completed task** — target -60% via compression + free-tier-first ordering. Verify: codeburn delta over 100-task run.
2. **Failover latency** — target p95 < 2 s to next provider on 429. Verify: injected-429 harness.
3. **Audit completeness** — target 100% of tool calls with path/env verdict + trace id. Verify: openlit trace sample, zero untraced calls.

## Roadmap
- **R1 (week 1):** T1+T2 up, single entrypoint, licence split, 429 failover test.
- **R2 (week 2):** compression + guard hooks, budget caps, codeburn feed, status page.
- **R3 (week 3):** runtime/sandbox tier, memory sidecar, orchestrator, openlit evals.

## Rollback
Per-tier git tags + `systemctl --user` unit revert; gateway keeps a direct-to-provider bypass flag so any tier can be cut without losing access.

## Verification criteria (gate to Phase 3)
- [ ] one listener, zero second dashboard reachable
- [ ] injected 429 fails over in <2 s, logged
- [ ] compression never mutates FATAL lines (byte-diff test)
- [ ] licence scan clean per tier
- [ ] rollback exercised once per tier
