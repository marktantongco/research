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
| Packages | 170 npm; system: ca-certificates, ffmpeg, g++, libgl, libglib, libsecret-1-0, make, nvidia, python3 |
| Impl matches | 268,965 hits / 19,929 files over 6 patterns |

Read first-hand: `README.md` (hero + free-tier budget card), `AGENTS.md` (single source of truth for architecture and hard rules).

## Architecture as documented

`AGENTS.md` is the canonical architecture doc; `CLAUDE.md`/`GEMINI.md` only carry deltas. Documented layers:

- `src/app/api/v1/` — Next.js 16 App Router entry points
- `open-sse/handlers/` — request processing (chat, embeddings)
- `open-sse/executors/` — provider-specific HTTP dispatch
- `open-sse/translator/` — OpenAI↔Claude↔Gemini format conversion
- `open-sse/transformer/` — Responses API ↔ Chat Completions
- `open-sse/services/` — routing, combo, rate limits, cache, compression
- `src/lib/db/` — SQLite domain modules with versioned migrations
- `open-sse/mcp-server/` — MCP server, 3 transports (stdio/SSE/Streamable HTTP), scope-based access
- `src/lib/a2a/` — JSON-RPC 2.0 agent protocol
- `src/lib/skills/`, `src/lib/memory/` — skill framework, persistent memory

`open-sse/services/` is where the blueprint actually plugs in. Live subdirectories confirming the chokepoint claim:

`accountFallback/`, `admission/`, `autoCombo/`, `cache/`, `combo/`, `compression/`, `decision/`, `promptql/`, `rateLimitManager/`, `routing/`, `sessionPool/`, `tokenRefresh/`, `usage/`

`routing/`, `combo/` and `decision/` are the router core; `compression/` is the seam where headroom drops in; `rateLimitManager/` + `admission/` + `usage/` are the budget layer.

## Advertised capability (README, claim — not verified here)

394 providers, 1,539 unique chat model IDs across 3,186 provider/model pairs, 140+ providers flagged free, 22 public routing strategies, RTK + Caveman stacked compression quoted at 15–95% (89% avg) token savings, free-token accounting published per pool with a live `/dashboard/free-tiers` page. Catalog audited 2026-11-23. Release rail targets a v3.9.0 LTS with a documented GO/NO-GO freeze.

Claim hygiene is better than average: the README separates "as others count" (11.3B) from "real today" (~90M) instead of quoting the flattering number alone.

## Quality signals

- Coverage ratchet enforced through `config/quality/quality-baseline.json` with blocking cycle checks — not a cosmetic script.
- `npm run check:docs-all` includes a fabricated-docs validator.
- 22 top-level dirs, 69 entries: monorepo with `src/`, `open-sse/`, `electron/`, `tests/`, `bin/`.
- Heavy doc i18n (10+ translated CHANGELOGs) inflates the Markdown LOC — read 7.8M total LOC as ~2.5M real TypeScript.

## Risks

1. **Size.** 30.6K files / 2.5M TS LOC. Vendoring it whole is unrealistic; the blueprint must pin a version and consume it as a service.
2. **Next.js 16 + Electron + SQLite** is a large runtime surface for a routing need.
3. **Breadth over depth.** 394 providers means per-provider executors are shallow; deep behaviour lives in shared services.
4. **README-to-code drift** is possible — the provider/model counts are dated measurements, not live assertions.

## Reuse verdict

**Adopt as spine, pin the version, do not fork.** Consume `open-sse/services/{routing,combo,decision}` as the routing contract and `compression/` as the headroom seam. Skip `electron/`, `src/lib/skills/`, `src/lib/memory/` and the MCP/A2A servers for a first integration — they are independent features, not routing dependencies.
