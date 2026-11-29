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
| Packages | 94 Go modules; system: build-essential, ca-certificates, git, tzdata |
| Impl matches | 15,528 hits / 1,114 files |

Read first-hand: `AGENTS.md` (commands, config, architecture, hard rules), `README.md` (provider table, sponsors).

## Architecture as documented

`AGENTS.md` states the contract plainly: a Go 1.26+ proxy serving OpenAI/Gemini/Claude/Codex-compatible APIs with OAuth and round-robin load balancing. Documented packages:

- `cmd/server/` — entrypoint
- `internal/api/` — Gin HTTP API (routes, middleware, modules); `internal/api/modules/amp/` adds Amp routes + reverse proxy
- `internal/thinking/` — reasoning pipeline, explicitly "canonical representation → per-provider translation"
- `internal/runtime/executor/` — per-provider executors including Codex WebSocket
- `internal/translator/` — provider protocol translators
- `internal/registry/` — model registry + remote updater
- `internal/store/`, `internal/managementasset/`, `internal/cache/`, `internal/watcher/`, `internal/wsrelay/`, `internal/usage/`
- `sdk/cliproxy/` — embeddable SDK (service/builder/watchers/pipeline)
- `internal/tui/` — Bubbletea TUI

Live `internal/` listing confirms the doc and adds `access`, `auth`, `credentialweight`, `discovery`, `githubauth`, `modelconfig`, `pluginhost`, `pluginstore`, `redisqueue`, `safemode`, `signature`, `wstunnel`.

## The hard rule worth inheriting

`AGENTS.md` line 54 is the most reusable artifact in this repo: payload configuration must be the **final semantic barrier** before dispatch in *every* executor — streaming, WebSocket, continuation, retry/fallback, image and token-count paths alike. Translation and normalization complete first, user payload rules apply exactly once to the final business payload, and nothing downstream may overwrite or restore filtered fields. Regression tests are mandatory for any new request-building path.

That ordering is the difference between a router that can safely rewrite a request and one that corrupts it on retry.

## Quality signals

- 1,572 test files against 2,730 total — a 57% test-file ratio.
- CI enforces build and test per PR (`pr-test-build.yml`), plus an `agents-md-guard.yml` that keeps `AGENTS.md` honest.
- Config hot-reload via `internal/watcher/`; storage is file-based by default with optional Postgres/git/object-store backends.
- Go-only 97.6% means one toolchain: `go build -o cli-proxy-api ./cmd/server` is the whole build.

## Risks

1. **Credential-heavy.** OAuth flows for Claude Code, Codex, Gemini, Antigravity, Devin, plus `credentialweight` and `auth` — the highest operational failure surface of the three spines.
2. **Sponsor/relay coupling.** The README's provider table is dominated by paid relay services (PackyCode, AICodeMirror, APIKEY.FUN, Fenno, Qiniu, Cubence). Free-tier economics depend on third parties.
3. **`internal/registry` remote updater** phones home for model catalogs; `--local-model` is the opt-out and must be set deliberately.
4. **1,572 test files is a maintenance cost** for anyone forking rather than consuming the binary.

## Reuse verdict

**Adopt as the daemon spine, consume the binary, do not fork.** Take three things: the executor/translator split, the payload-barrier ordering rule, and the embeddable `sdk/cliproxy/` entry. Skip `internal/tui/` and the sponsor-backed relay providers for a first integration.
