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
