# GitHub Research Report: .

Generated: 2026-11-28 03:14

---

## Executive Summary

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

## 1. Discovery Statistics

- Repos discovered: **283** from **1** sources
- After filtering: **44** repos (top by composite score)
- Deep-dived: **3** repos

### Repos by Source

| Source | Count |
| ------ | ------: |
| unknown | 283 |

### Repos by Language

| Language | Count |
| ------ | ------: |
| Unknown | 283 |

### Stars Distribution

- Min: **0** | Max: **469467** | Median: **7069** | Mean: **24173.2**
- P25: **1189** | P75: **30785**

### Composite Score Distribution

| Score Range | Count |
| ------ | ------: |
| 0.0-0.2 | 283 |
| 0.2-0.4 | 0 |
| 0.4-0.6 | 0 |
| 0.6-0.8 | 0 |
| 0.8-1.0 | 0 |

### Activity

- Pushed in last 90 days: **0**
- Pushed in last year: **0**
- Older / unknown: **283**

### ML Frameworks

| Framework | Repos |
| ------ | ------: |
| PyTorch | 1 |

### License Distribution

| License | Count |
| ------ | ------: |
| MIT | 143 |
| Apache-2.0 | 81 |
| NOASSERTION | 33 |
| AGPL-3.0 | 9 |
| none | 7 |
| GPL-3.0 | 6 |
| BSD-3-Clause | 2 |
| LGPL-3.0 | 1 |
| CC0-1.0 | 1 |

## 2. Top Repositories

| Rank | Repo | Stars | Language | Composite | Description |
| ------: | ------ | ------: | ------ | ------: | ------ |
| 1 | [](https://github.com/) | 59010 |  | 0.000 |  |
| 2 | [](https://github.com/) | 88837 |  | 0.000 |  |
| 3 | [](https://github.com/) | 32633 |  | 0.000 |  |
| 4 | [](https://github.com/) | 55043 |  | 0.000 |  |
| 5 | [](https://github.com/) | 71816 |  | 0.000 |  |
| 6 | [](https://github.com/) | 80143 |  | 0.000 |  |
| 7 | [](https://github.com/) | 34298 |  | 0.000 |  |
| 8 | [](https://github.com/) | 118360 |  | 0.000 |  |
| 9 | [](https://github.com/) | 33407 |  | 0.000 |  |
| 10 | [](https://github.com/) | 13940 |  | 0.000 |  |
| 11 | [](https://github.com/) | 14921 |  | 0.000 |  |
| 12 | [](https://github.com/) | 82084 |  | 0.000 |  |
| 13 | [](https://github.com/) | 3092 |  | 0.000 |  |
| 14 | [](https://github.com/) | 9820 |  | 0.000 |  |
| 15 | [](https://github.com/) | 129564 |  | 0.000 |  |
| 16 | [](https://github.com/) | 150463 |  | 0.000 |  |
| 17 | [](https://github.com/) | 93275 |  | 0.000 |  |
| 18 | [](https://github.com/) | 119099 |  | 0.000 |  |
| 19 | [](https://github.com/) | 42694 |  | 0.000 |  |
| 20 | [](https://github.com/) | 54325 |  | 0.000 |  |
| 21 | [](https://github.com/) | 41180 |  | 0.000 |  |
| 22 | [](https://github.com/) | 7069 |  | 0.000 |  |
| 23 | [](https://github.com/) | 4918 |  | 0.000 |  |
| 24 | [](https://github.com/) | 27050 |  | 0.000 |  |
| 25 | [](https://github.com/) | 1022 |  | 0.000 |  |
| 26 | [](https://github.com/) | 11866 |  | 0.000 |  |
| 27 | [](https://github.com/) | 111 |  | 0.000 |  |
| 28 | [](https://github.com/) | 113 |  | 0.000 |  |
| 29 | [](https://github.com/) | 53 |  | 0.000 |  |
| 30 | [](https://github.com/) | 642 |  | 0.000 |  |

## 3. Deep Analysis Summaries

### CLIProxyAPI

# CLIProxyAPI — deep-dive analysis

- **Repo**: `router-for-me/CLIProxyAPI` (MIT, Go)
- **Role in blueprint**: BASE spine #2 — single static binary daemon, OpenAI-compatible, credential/executor layer
- **Phase 5 score**: 7.87/10 — highest mean in the candidate set; 9,059 forks, 59,010 stars, actively pushed 2026-11-19

## Evidence base

| Artifact | Value |
|--|--|
| Files scanned | 2,730 |
| Total LOC | 980,764 |
| Language mix | Go 957K (97.6%), JSON 12.3K, Markdown 4.1K, YAML 2.5K, C 2.2K, Rust 2.0K, Python 590, Shell 71 |
| Test files | 1,572 |
| Doc files | 33 |
| Key files | 15 |
| P...

### OmniRoute

# OmniRoute — deep-dive analysis

- **Repo**: `cheaper-inference/OmniRoute` (MIT, TypeScript)
- **Role in blueprint**: BASE spine #1 — gateway chokepoint for provider fan-out, quota and compression
- **Phase 5 score**: 7.60/10 mean over 15 dims, lowest integration surface among gateway candidates

## Evidence base

| Artifact | Value |
|--|--|
| Files scanned | 30,659 |
| Total LOC | 7,839,991 |
| Language mix | Markdown 3.82M, TypeScript 2.51M, JSON 1.45M, YAML 51.6K, Shell 4.1K, JS 2.6K, Python 1.3K, C 133 |
| Test files | 10,742 |
| Doc files | 11,171 |
| Key files | 320 |
| Packages | 1...

### headroom

# headroom — deep-dive analysis

- **Repo**: `headroomlabs-ai/headroom` (Apache-2.0, Python + Rust)
- **Role in blueprint**: **compression stage inside the gateway** — not a spine; cannot host other components
- **Phase 5 score**: 8.33/10 — highest raw score, but disqualified as a spine ("No — compression library, but must sit inside the gateway")

## Evidence base

| Artifact | Value |
|--|--|
| Files scanned | 2,908 |
| Total LOC | 821,429 |
| Language mix | Python 572.9K, Rust 89.9K, JSON 85.6K, Markdown 21.9K, JS 21.9K, TS 20.5K, YAML 5.4K, Shell 3.1K, C 164 |
| Test files | 1,542 |
| D...

## 4. Cross-Repository Comparison

# Cross-Repository Comparison

Three deep-dived repos across 10 structural dimensions. Zero dependency overlap between any pair.

| dimension | CLIProxyAPI | OmniRoute | headroom |
|--|--|--|--|
| primary_language | Go | Markdown | Python |
| total_loc | 980,764 | 7,839,991 | 821,429 |
| total_files | 2,730 | 30,659 | 2,908 |
| stars | 59,010 | 88,837 | 80,143 |
| ml_framework | - | - | huggingface, onnx, pytorch |
| has_tests | 1 | 1 | 1 |
| has_docker | 1 | 1 | 1 |
| license | MIT | MIT | Apache-2.0 |
| entry_points | .github/scripts/refresh-model-catalogs.sh, Dockerfile, docker-build.sh, examples/plugin/Makefile | .husky/commit-msg, .husky/pre-commit, .husky/pre-push, Dockerfile | .devcontainer/Dockerfile, .devcontainer/post-create.sh, .github/actions/release-slack-notification/build_payload.py, .github/scripts/pr-health-labels.py |
| config_format | toml | json | toml |

## Read of the table

- **Languages are disjoint** (Go / TS-dominant / Python) — no shared toolchain, so each stays in its native runtime and the merge is process-boundary, not source-level.
- **All three ship tests and a Dockerfile** — the capability floor is uniform; differentiators are elsewhere.
- **Only headroom carries ML frameworks** (huggingface, onnx, pytorch) — the one component whose install weight is not free.
- **OmniRoute is ~8x the file count and ~8x the LOC of either other repo** — integration centre of gravity, pin rather than vendor.
- **Zero dependency overlap** — no version-conflict reconciliation needed across tiers.
- **Licences are MIT / MIT / Apache-2.0** — compatible one-way; ELv2 components stay plugins.

## 5. Technique-to-Code Mapping

# Technique Map — research concept → code location

Each row maps a capability the research topic needs to the concrete place in a deep-dived repo that implements it, with the verdict on whether to reuse it.

| # | Concept needed | Repo | Location | Verdict |
|--:|--|--|--|--|
| 1 | Provider fan-out across many backends | OmniRoute | `open-sse/executors/`, `open-sse/handlers/` | reuse |
| 2 | Routing strategy selection | OmniRoute | `open-sse/services/routing/`, `open-sse/services/decision/`, `open-sse/services/combo/` | reuse — core contract |
| 3 | Automatic fallback on provider failure | OmniRoute | `open-sse/services/accountFallback/`, `accountSelector.ts`, `accountSemaphore.ts` | reuse |
| 4 | Quota / budget admission | OmniRoute | `open-sse/services/rateLimitManager/`, `admission/`, `usage/` | reuse |
| 5 | Token compression seam | OmniRoute | `open-sse/services/compression/` | reuse as the call site |
| 6 | Compression algorithm itself | headroom | `headroom/compress.py`, `headroom/transforms/content_router.py` | reuse as library |
| 7 | Compression proxy (fallback path) | headroom | `headroom/proxy/server.py`, `headroom/proxy/handlers/openai.py` | optional |
| 8 | Wire-format translation OpenAI↔Claude↔Gemini | OmniRoute | `open-sse/translator/`, `open-sse/transformer/` | reuse |
| 9 | Same translation, Go side | CLIProxyAPI | `internal/translator/` | reuse if staying Go-native |
| 10 | Payload-configuration ordering rule | CLIProxyAPI | `AGENTS.md` line 54 | adopt as a written invariant |
| 11 | Per-provider dispatch executors | CLIProxyAPI | `internal/runtime/executor/` (incl. Codex WebSocket) | reuse |
| 12 | OAuth / credential acquisition | CLIProxyAPI | `internal/auth/`, `internal/githubauth/`, `internal/access/` | reuse |
| 13 | Credential weighting | CLIProxyAPI | `internal/credentialweight/` | reuse |
| 14 | Thinking / reasoning normalization | CLIProxyAPI | `internal/thinking/` (`ApplyThinking`, `validate.go`, `convert.go`) | reuse |
| 15 | Embeddable server SDK | CLIProxyAPI | `sdk/cliproxy/` | reuse |
| 16 | Model registry | CLIProxyAPI | `internal/registry/`, `modelconfig/` | reuse; `--local-model` to stop remote updates |
| 17 | Config hot-reload | CLIProxyAPI | `internal/watcher/` | reuse |
| 18 | Usage / token accounting | CLIProxyAPI | `internal/usage/` | reuse |
| 19 | MCP tool server | OmniRoute | `open-sse/mcp-server/` (stdio/SSE/Streamable HTTP) | skip on first pass |
| 20 | A2A agent protocol | OmniRoute | `src/lib/a2a/` | skip on first pass |
| 21 | Persistent memory / skills | OmniRoute | `src/lib/memory/`, `src/lib/skills/` | skip on first pass |
| 22 | Desktop shell | OmniRoute | `electron/` | skip — service deploy only |
| 23 | Terminal UI | CLIProxyAPI | `internal/tui/` | skip |
| 24 | Evals / benchmarks | headroom | `headroom/evals/`, `benchmarks/` | reuse for fidelity checks |

## Ordering constraint (non-negotiable)

The compression call (#5/#6) sits **after** translation (#8) and **before** dispatch (#1/#11), and user payload rules apply exactly once at the end (#10). Compression before translation compresses the wrong representation; after dispatch it saves nothing on the wire.

## Coverage gaps

No repo supplies: verifiable free-tier accounting (counters exist, external quota truth does not), egress secret scanning, or a Linux-native service mode for the whole stack. These are build items, not reuse items.

## 6. Integration Blueprint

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

## 7. Reusable Components

# Reuse Catalog

Per-component reuse list for the R1–R3 roadmap. Each entry names what is taken, from where, under which licence, and what is explicitly not taken.

## T1 TRANSPORT — `router-for-me/CLIProxyAPI` (MIT)

**Take**
- `internal/runtime/executor/` — per-provider dispatch incl. Codex WebSocket
- `internal/translator/` — provider wire formats
- `internal/thinking/` — `ApplyThinking`, `validate.go`, `convert.go` (canonical → per-provider)
- `internal/auth/`, `internal/githubauth/`, `internal/access/`, `internal/credentialweight/` — credential acquisition and weighting
- `internal/watcher/` — config hot-reload
- `internal/usage/` — token accounting
- `internal/registry/` + `modelconfig/` — model registry (`--local-model` to disable remote update)
- `sdk/cliproxy/` — embeddable entry
- `AGENTS.md` line 54 — payload-barrier ordering rule, adopted as a written invariant with regression tests

**Not taken**: `internal/tui/` (Bubbletea), the sponsor relay providers (PackyCode, AICodeMirror, APIKEY.FUN, Fenno, Qiniu, Cubence), Postgres/git/object storage backends (file store is enough at R1).

## T2 DECISION — `cheaper-inference/OmniRoute` (MIT)

**Take**
- `open-sse/services/routing/`, `decision/`, `combo/` — strategy selection
- `open-sse/services/accountFallback/`, `accountSelector.ts`, `accountSemaphore.ts` — failover
- `open-sse/services/rateLimitManager/`, `admission/`, `usage/` — quota and budget
- `open-sse/services/compression/` — the headroom call site
- `open-sse/translator/`, `open-sse/transformer/` — format conversion
- `open-sse/executors/`, `open-sse/handlers/` — dispatch and request handling

**Not taken on first pass**: `electron/` (desktop shell), `open-sse/mcp-server/`, `src/lib/a2a/`, `src/lib/skills/`, `src/lib/memory/`, the doc i18n tree.

## T2a COMPRESS — `headroomlabs-ai/headroom` (Apache-2.0)

**Take**
- `headroom/compress.py` — `compress()` and `CompressResult`
- `headroom/transforms/content_router.py` — transform selection
- `headroom/evals/`, `benchmarks/adversarial_ccr_tests.py` — fidelity tests for the FATAL-anchor guarantee

**Not taken**: `headroom/proxy/` (debug fallback only), `headroom/cli/wrap.py`, the ML extras (huggingface/onnx/pytorch) at R1.

Pin `headroom-ai` by exact version — the PyPI name `headroom` is a different project. Run with `HEADROOM_OFFLINE=1`.

## T2b GUARD — `FailproofAI/failproofai`

Path and env enforcement on the request path. Adopted at R2.

## T3 RUNTIME — `sandbaseai/sandbase-harness` (Apache-2.0)

Sessions, sandbox, credentials, audit, MCP bridge. Adopted at R3, after T1/T2 are stable.

## T4 ORCHESTRATION — `OrchestratorInc/agent-orchestrator` (Apache-2.0)

Fleet supervision and branch/CI hygiene. Adopted at R3. Orca deferred — overlapping.

## T5 EVIDENCE — `openlit/openlit` (Apache-2.0) + `getagentseal/codeburn`

OTel traces, evals, cost at the edge; codeburn supplies the spend signal that feeds budget caps. Adopted at R2/R3.

## Memory sidecar — `tigerless-labs/agent-memory`

Markdown SSOT plus sqlite cache. Sidecar, never a tier.

## Deferred / rejected

| Repo | Status | Reason |
|--|--|--|
| `mksglu/context-mode` | plugin only, never vendored | ELv2 — source-available, not OSI |
| `Orca` | REJECT | duplicate orchestration |
| `ruflo` | INVESTIGATE | superseded by sandbase runtime |
| `AetherAI3/Unlimited-Context-LLM` | INVESTIGATE | billion-token pool not on critical path |

## Licence split

MIT core (CLIProxyAPI, OmniRoute) and Apache-2.0 tier (headroom, sandbase, openlit) are one-way compatible. `LICENSES/MIT` + `LICENSES/Apache-2.0` with per-file SPDX headers; ELv2 stays outside the tree.

## Appendix A: Full Repo Database

| Repo | Stars | Language | Score | Source | Description |
| ------ | ------: | ------ | ------: | ------ | ------ |
| [](https://github.com/) | 469467 |  | 0.000 |  |  |
| [](https://github.com/) | 211396 |  | 0.000 |  |  |
| [](https://github.com/) | 197568 |  | 0.000 |  |  |
| [](https://github.com/) | 194651 |  | 0.000 |  |  |
| [](https://github.com/) | 159625 |  | 0.000 |  |  |
| [](https://github.com/) | 119099 |  | 0.000 |  |  |
| [](https://github.com/) | 118770 |  | 0.000 |  |  |
| [](https://github.com/) | 118360 |  | 0.000 |  |  |
| [](https://github.com/) | 115033 |  | 0.000 |  |  |
| [](https://github.com/) | 113294 |  | 0.000 |  |  |
| [](https://github.com/) | 108941 |  | 0.000 |  |  |
| [](https://github.com/) | 108461 |  | 0.000 |  |  |
| [](https://github.com/) | 104344 |  | 0.000 |  |  |
| [](https://github.com/) | 97972 |  | 0.000 |  |  |
| [](https://github.com/) | 94434 |  | 0.000 |  |  |
| [](https://github.com/) | 93275 |  | 0.000 |  |  |
| [](https://github.com/) | 90936 |  | 0.000 |  |  |
| [](https://github.com/) | 85946 |  | 0.000 |  |  |
| [](https://github.com/) | 85856 |  | 0.000 |  |  |
| [](https://github.com/) | 83726 |  | 0.000 |  |  |
| [](https://github.com/) | 82084 |  | 0.000 |  |  |
| [](https://github.com/) | 80143 |  | 0.000 |  |  |
| [](https://github.com/) | 79864 |  | 0.000 |  |  |
| [](https://github.com/) | 75258 |  | 0.000 |  |  |
| [](https://github.com/) | 71141 |  | 0.000 |  |  |
| [](https://github.com/) | 71001 |  | 0.000 |  |  |
| [](https://github.com/) | 69226 |  | 0.000 |  |  |
| [](https://github.com/) | 68916 |  | 0.000 |  |  |
| [](https://github.com/) | 68441 |  | 0.000 |  |  |
| [](https://github.com/) | 68433 |  | 0.000 |  |  |
| [](https://github.com/) | 66061 |  | 0.000 |  |  |
| [](https://github.com/) | 65116 |  | 0.000 |  |  |
| [](https://github.com/) | 63742 |  | 0.000 |  |  |
| [](https://github.com/) | 61693 |  | 0.000 |  |  |
| [](https://github.com/) | 61426 |  | 0.000 |  |  |
| [](https://github.com/) | 58816 |  | 0.000 |  |  |
| [](https://github.com/) | 58352 |  | 0.000 |  |  |
| [](https://github.com/) | 58313 |  | 0.000 |  |  |
| [](https://github.com/) | 58124 |  | 0.000 |  |  |
| [](https://github.com/) | 57829 |  | 0.000 |  |  |
| [](https://github.com/) | 55541 |  | 0.000 |  |  |
| [](https://github.com/) | 54325 |  | 0.000 |  |  |
| [](https://github.com/) | 53859 |  | 0.000 |  |  |
| [](https://github.com/) | 53658 |  | 0.000 |  |  |
| [](https://github.com/) | 53225 |  | 0.000 |  |  |
| [](https://github.com/) | 51855 |  | 0.000 |  |  |
| [](https://github.com/) | 49987 |  | 0.000 |  |  |
| [](https://github.com/) | 48868 |  | 0.000 |  |  |
| [](https://github.com/) | 47951 |  | 0.000 |  |  |
| [](https://github.com/) | 45919 |  | 0.000 |  |  |
| [](https://github.com/) | 42760 |  | 0.000 |  |  |
| [](https://github.com/) | 42694 |  | 0.000 |  |  |
| [](https://github.com/) | 42471 |  | 0.000 |  |  |
| [](https://github.com/) | 41352 |  | 0.000 |  |  |
| [](https://github.com/) | 41180 |  | 0.000 |  |  |
| [](https://github.com/) | 40753 |  | 0.000 |  |  |
| [](https://github.com/) | 40487 |  | 0.000 |  |  |
| [](https://github.com/) | 39601 |  | 0.000 |  |  |
| [](https://github.com/) | 38641 |  | 0.000 |  |  |
| [](https://github.com/) | 38462 |  | 0.000 |  |  |
| [](https://github.com/) | 37973 |  | 0.000 |  |  |
| [](https://github.com/) | 37348 |  | 0.000 |  |  |
| [](https://github.com/) | 37074 |  | 0.000 |  |  |
| [](https://github.com/) | 36105 |  | 0.000 |  |  |
| [](https://github.com/) | 34584 |  | 0.000 |  |  |
| [](https://github.com/) | 34298 |  | 0.000 |  |  |
| [](https://github.com/) | 33407 |  | 0.000 |  |  |
| [](https://github.com/) | 31674 |  | 0.000 |  |  |
| [](https://github.com/) | 31534 |  | 0.000 |  |  |
| [](https://github.com/) | 31124 |  | 0.000 |  |  |
| [](https://github.com/) | 30785 |  | 0.000 |  |  |
| [](https://github.com/) | 30782 |  | 0.000 |  |  |
| [](https://github.com/) | 30123 |  | 0.000 |  |  |
| [](https://github.com/) | 29874 |  | 0.000 |  |  |
| [](https://github.com/) | 28421 |  | 0.000 |  |  |
| [](https://github.com/) | 28216 |  | 0.000 |  |  |
| [](https://github.com/) | 28140 |  | 0.000 |  |  |
| [](https://github.com/) | 27994 |  | 0.000 |  |  |
| [](https://github.com/) | 27706 |  | 0.000 |  |  |
| [](https://github.com/) | 27050 |  | 0.000 |  |  |
| [](https://github.com/) | 26682 |  | 0.000 |  |  |
| [](https://github.com/) | 25624 |  | 0.000 |  |  |
| [](https://github.com/) | 25620 |  | 0.000 |  |  |
| [](https://github.com/) | 24946 |  | 0.000 |  |  |
| [](https://github.com/) | 24904 |  | 0.000 |  |  |
| [](https://github.com/) | 24712 |  | 0.000 |  |  |
| [](https://github.com/) | 23285 |  | 0.000 |  |  |
| [](https://github.com/) | 23174 |  | 0.000 |  |  |
| [](https://github.com/) | 21999 |  | 0.000 |  |  |
| [](https://github.com/) | 21905 |  | 0.000 |  |  |
| [](https://github.com/) | 21600 |  | 0.000 |  |  |
| [](https://github.com/) | 21493 |  | 0.000 |  |  |
| [](https://github.com/) | 21345 |  | 0.000 |  |  |
| [](https://github.com/) | 21074 |  | 0.000 |  |  |
| [](https://github.com/) | 20293 |  | 0.000 |  |  |
| [](https://github.com/) | 19467 |  | 0.000 |  |  |
| [](https://github.com/) | 18342 |  | 0.000 |  |  |
| [](https://github.com/) | 18192 |  | 0.000 |  |  |
| [](https://github.com/) | 17598 |  | 0.000 |  |  |
| [](https://github.com/) | 16404 |  | 0.000 |  |  |
| [](https://github.com/) | 16144 |  | 0.000 |  |  |
| [](https://github.com/) | 15499 |  | 0.000 |  |  |
| [](https://github.com/) | 15344 |  | 0.000 |  |  |
| [](https://github.com/) | 14921 |  | 0.000 |  |  |
| [](https://github.com/) | 14678 |  | 0.000 |  |  |
| [](https://github.com/) | 14670 |  | 0.000 |  |  |
| [](https://github.com/) | 14627 |  | 0.000 |  |  |
| [](https://github.com/) | 14505 |  | 0.000 |  |  |
| [](https://github.com/) | 13940 |  | 0.000 |  |  |
| [](https://github.com/) | 11915 |  | 0.000 |  |  |
| [](https://github.com/) | 11701 |  | 0.000 |  |  |
| [](https://github.com/) | 11438 |  | 0.000 |  |  |
| [](https://github.com/) | 11423 |  | 0.000 |  |  |
| [](https://github.com/) | 11387 |  | 0.000 |  |  |
| [](https://github.com/) | 11343 |  | 0.000 |  |  |
| [](https://github.com/) | 11164 |  | 0.000 |  |  |
| [](https://github.com/) | 10429 |  | 0.000 |  |  |
| [](https://github.com/) | 10291 |  | 0.000 |  |  |
| [](https://github.com/) | 10224 |  | 0.000 |  |  |
| [](https://github.com/) | 10112 |  | 0.000 |  |  |
| [](https://github.com/) | 9970 |  | 0.000 |  |  |
| [](https://github.com/) | 9954 |  | 0.000 |  |  |
| [](https://github.com/) | 9820 |  | 0.000 |  |  |
| [](https://github.com/) | 9633 |  | 0.000 |  |  |
| [](https://github.com/) | 9457 |  | 0.000 |  |  |
| [](https://github.com/) | 9281 |  | 0.000 |  |  |
| [](https://github.com/) | 8896 |  | 0.000 |  |  |
| [](https://github.com/) | 8778 |  | 0.000 |  |  |
| [](https://github.com/) | 8738 |  | 0.000 |  |  |
| [](https://github.com/) | 8322 |  | 0.000 |  |  |
| [](https://github.com/) | 8197 |  | 0.000 |  |  |
| [](https://github.com/) | 8195 |  | 0.000 |  |  |
| [](https://github.com/) | 8082 |  | 0.000 |  |  |
| [](https://github.com/) | 7988 |  | 0.000 |  |  |
| [](https://github.com/) | 7817 |  | 0.000 |  |  |
| [](https://github.com/) | 7815 |  | 0.000 |  |  |
| [](https://github.com/) | 7750 |  | 0.000 |  |  |
| [](https://github.com/) | 7500 |  | 0.000 |  |  |
| [](https://github.com/) | 7336 |  | 0.000 |  |  |
| [](https://github.com/) | 7274 |  | 0.000 |  |  |
| [](https://github.com/) | 7242 |  | 0.000 |  |  |
| [](https://github.com/) | 7069 |  | 0.000 |  |  |
| [](https://github.com/) | 6834 |  | 0.000 |  |  |
| [](https://github.com/) | 6724 |  | 0.000 |  |  |
| [](https://github.com/) | 6560 |  | 0.000 |  |  |
| [](https://github.com/) | 6554 |  | 0.000 |  |  |
| [](https://github.com/) | 6506 |  | 0.000 |  |  |
| [](https://github.com/) | 6477 |  | 0.000 |  |  |
| [](https://github.com/) | 6386 |  | 0.000 |  |  |
| [](https://github.com/) | 6381 |  | 0.000 |  |  |
| [](https://github.com/) | 6373 |  | 0.000 |  |  |
| [](https://github.com/) | 6155 |  | 0.000 |  |  |
| [](https://github.com/) | 5996 |  | 0.000 |  |  |
| [](https://github.com/) | 5926 |  | 0.000 |  |  |
| [](https://github.com/) | 5527 |  | 0.000 |  |  |
| [](https://github.com/) | 5478 |  | 0.000 |  |  |
| [](https://github.com/) | 5445 |  | 0.000 |  |  |
| [](https://github.com/) | 5385 |  | 0.000 |  |  |
| [](https://github.com/) | 5190 |  | 0.000 |  |  |
| [](https://github.com/) | 4918 |  | 0.000 |  |  |
| [](https://github.com/) | 4860 |  | 0.000 |  |  |
| [](https://github.com/) | 4543 |  | 0.000 |  |  |
| [](https://github.com/) | 4412 |  | 0.000 |  |  |
| [](https://github.com/) | 4387 |  | 0.000 |  |  |
| [](https://github.com/) | 4321 |  | 0.000 |  |  |
| [](https://github.com/) | 4221 |  | 0.000 |  |  |
| [](https://github.com/) | 4190 |  | 0.000 |  |  |
| [](https://github.com/) | 4139 |  | 0.000 |  |  |
| [](https://github.com/) | 4137 |  | 0.000 |  |  |
| [](https://github.com/) | 4072 |  | 0.000 |  |  |
| [](https://github.com/) | 3875 |  | 0.000 |  |  |
| [](https://github.com/) | 3874 |  | 0.000 |  |  |
| [](https://github.com/) | 3800 |  | 0.000 |  |  |
| [](https://github.com/) | 3781 |  | 0.000 |  |  |
| [](https://github.com/) | 3718 |  | 0.000 |  |  |
| [](https://github.com/) | 3690 |  | 0.000 |  |  |
| [](https://github.com/) | 3547 |  | 0.000 |  |  |
| [](https://github.com/) | 3422 |  | 0.000 |  |  |
| [](https://github.com/) | 3393 |  | 0.000 |  |  |
| [](https://github.com/) | 3092 |  | 0.000 |  |  |
| [](https://github.com/) | 3030 |  | 0.000 |  |  |
| [](https://github.com/) | 2907 |  | 0.000 |  |  |
| [](https://github.com/) | 2890 |  | 0.000 |  |  |
| [](https://github.com/) | 2820 |  | 0.000 |  |  |
| [](https://github.com/) | 2754 |  | 0.000 |  |  |
| [](https://github.com/) | 2675 |  | 0.000 |  |  |
| [](https://github.com/) | 2648 |  | 0.000 |  |  |
| [](https://github.com/) | 2611 |  | 0.000 |  |  |
| [](https://github.com/) | 2597 |  | 0.000 |  |  |
| [](https://github.com/) | 2577 |  | 0.000 |  |  |
| [](https://github.com/) | 2539 |  | 0.000 |  |  |
| [](https://github.com/) | 2444 |  | 0.000 |  |  |
| [](https://github.com/) | 2421 |  | 0.000 |  |  |
| [](https://github.com/) | 2236 |  | 0.000 |  |  |
| [](https://github.com/) | 2201 |  | 0.000 |  |  |
| [](https://github.com/) | 2127 |  | 0.000 |  |  |
| [](https://github.com/) | 2104 |  | 0.000 |  |  |
| [](https://github.com/) | 1975 |  | 0.000 |  |  |
| [](https://github.com/) | 1961 |  | 0.000 |  |  |
| [](https://github.com/) | 1890 |  | 0.000 |  |  |
| [](https://github.com/) | 1890 |  | 0.000 |  |  |
| [](https://github.com/) | 1787 |  | 0.000 |  |  |
| [](https://github.com/) | 1736 |  | 0.000 |  |  |
| [](https://github.com/) | 1708 |  | 0.000 |  |  |
| [](https://github.com/) | 1628 |  | 0.000 |  |  |
| [](https://github.com/) | 1552 |  | 0.000 |  |  |
| [](https://github.com/) | 1475 |  | 0.000 |  |  |
| [](https://github.com/) | 1411 |  | 0.000 |  |  |
| [](https://github.com/) | 1353 |  | 0.000 |  |  |
| [](https://github.com/) | 1262 |  | 0.000 |  |  |
| [](https://github.com/) | 1248 |  | 0.000 |  |  |
| [](https://github.com/) | 1232 |  | 0.000 |  |  |
| [](https://github.com/) | 1227 |  | 0.000 |  |  |
| [](https://github.com/) | 1189 |  | 0.000 |  |  |
| [](https://github.com/) | 1183 |  | 0.000 |  |  |
| [](https://github.com/) | 1088 |  | 0.000 |  |  |
| [](https://github.com/) | 1068 |  | 0.000 |  |  |
| [](https://github.com/) | 1022 |  | 0.000 |  |  |
| [](https://github.com/) | 1002 |  | 0.000 |  |  |
| [](https://github.com/) | 983 |  | 0.000 |  |  |
| [](https://github.com/) | 962 |  | 0.000 |  |  |
| [](https://github.com/) | 930 |  | 0.000 |  |  |
| [](https://github.com/) | 896 |  | 0.000 |  |  |
| [](https://github.com/) | 884 |  | 0.000 |  |  |
| [](https://github.com/) | 875 |  | 0.000 |  |  |
| [](https://github.com/) | 871 |  | 0.000 |  |  |
| [](https://github.com/) | 850 |  | 0.000 |  |  |
| [](https://github.com/) | 842 |  | 0.000 |  |  |
| [](https://github.com/) | 825 |  | 0.000 |  |  |
| [](https://github.com/) | 804 |  | 0.000 |  |  |
| [](https://github.com/) | 787 |  | 0.000 |  |  |
| [](https://github.com/) | 775 |  | 0.000 |  |  |
| [](https://github.com/) | 757 |  | 0.000 |  |  |
| [](https://github.com/) | 744 |  | 0.000 |  |  |
| [](https://github.com/) | 737 |  | 0.000 |  |  |
| [](https://github.com/) | 682 |  | 0.000 |  |  |
| [](https://github.com/) | 658 |  | 0.000 |  |  |
| [](https://github.com/) | 642 |  | 0.000 |  |  |
| [](https://github.com/) | 615 |  | 0.000 |  |  |
| [](https://github.com/) | 583 |  | 0.000 |  |  |
| [](https://github.com/) | 581 |  | 0.000 |  |  |
| [](https://github.com/) | 574 |  | 0.000 |  |  |
| [](https://github.com/) | 566 |  | 0.000 |  |  |
| [](https://github.com/) | 552 |  | 0.000 |  |  |
| [](https://github.com/) | 551 |  | 0.000 |  |  |
| [](https://github.com/) | 537 |  | 0.000 |  |  |
| [](https://github.com/) | 487 |  | 0.000 |  |  |
| [](https://github.com/) | 476 |  | 0.000 |  |  |
| [](https://github.com/) | 468 |  | 0.000 |  |  |
| [](https://github.com/) | 455 |  | 0.000 |  |  |
| [](https://github.com/) | 452 |  | 0.000 |  |  |
| [](https://github.com/) | 449 |  | 0.000 |  |  |
| [](https://github.com/) | 411 |  | 0.000 |  |  |
| [](https://github.com/) | 240 |  | 0.000 |  |  |
| [](https://github.com/) | 227 |  | 0.000 |  |  |
| [](https://github.com/) | 205 |  | 0.000 |  |  |
| [](https://github.com/) | 190 |  | 0.000 |  |  |
| [](https://github.com/) | 181 |  | 0.000 |  |  |
| [](https://github.com/) | 113 |  | 0.000 |  |  |
| [](https://github.com/) | 77 |  | 0.000 |  |  |
| [](https://github.com/) | 73 |  | 0.000 |  |  |
| [](https://github.com/) | 70 |  | 0.000 |  |  |
| [](https://github.com/) | 54 |  | 0.000 |  |  |
| [](https://github.com/) | 36 |  | 0.000 |  |  |
| [](https://github.com/) | 29 |  | 0.000 |  |  |
| [](https://github.com/) | 7 |  | 0.000 |  |  |
| [](https://github.com/) | 7 |  | 0.000 |  |  |
| [](https://github.com/) | 3 |  | 0.000 |  |  |
| [](https://github.com/) | 3 |  | 0.000 |  |  |
| [](https://github.com/) | 2 |  | 0.000 |  |  |
| [](https://github.com/) | 2 |  | 0.000 |  |  |
| [](https://github.com/) | 2 |  | 0.000 |  |  |
| [](https://github.com/) | 1 |  | 0.000 |  |  |
| [](https://github.com/) | 1 |  | 0.000 |  |  |
| [](https://github.com/) | 1 |  | 0.000 |  |  |
| [](https://github.com/) | 1 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |
| [](https://github.com/) | 0 |  | 0.000 |  |  |

## Appendix B: Methodology

- **Phase 1: Intake** -- Parse deep-research output for GitHub URLs, paper references, and search keywords
- **Phase 2: Discovery** -- Multi-source search (GitHub repo search, Papers With Code, GitHub code search, direct URLs)
- **Phase 3: Scoring & Filtering** -- Composite score = relevance x 0.4 + quality x 0.35 + activity x 0.25; select top repos
- **Phase 4: Deep Dive** -- Shallow clone + deep code reading of top repos (architecture, algorithms, quality, reusability)
- **Phase 5: Cross-Repo Analysis** -- Comparison matrix, technique-to-code mapping, gap analysis
- **Phase 6: Integration Blueprint** -- Recommended architecture, reuse catalog, license compatibility, effort estimates
