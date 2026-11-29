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
