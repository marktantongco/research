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
| Doc files | 216 |
| Key files | 170 |
| Packages | 67; system: cuda, curl, g++; ML: huggingface, onnx, pytorch |
| Impl matches | 15,487 hits / 1,454 files |

Read first-hand: `README.md` (library/proxy/wrap surfaces, measured savings), `AGENTS.md` (API contract, repo layout, claim discipline).

## Three surfaces

1. **Library** — `from headroom import compress`; `compress(messages, model=...)` returns `.messages`, `.tokens_before`, `.tokens_after`, `.tokens_saved`, `.compression_ratio`, `.transforms_applied`. In-process, no API key, no model download.
2. **Proxy** — `headroom proxy --port 8787`, any language, zero code change.
3. **Agent wrap** — `headroom wrap claude|codex|cursor|opencode|aider|…`, undo with `headroom unwrap <tool>`.

Only tool and assistant messages are compressed; user messages are untouched unless `compress_user_messages=True`. `HEADROOM_OFFLINE=1` makes the run zero-network.

## Implementation layout

Python package `headroom/` (backends, cache, capture, ccr, compression, evals, graph, image, integrations, learn, mcp_registry, memory, models, observability, perf, pricing), Rust core + PyO3 in `crates/{headroom-core,headroom-parity,headroom-proxy,headroom-py,headroom-simulators}`, TypeScript SDK in `sdk/typescript/`, Next.js docs site.

`headroom/proxy/handlers/openai.py` (12.1K) and `headroom/proxy/server.py` (7.2K) are the proxy hot path; `headroom/transforms/content_router.py` (8.1K) is the transform selector; `headroom/cli/wrap.py` (9.0K) is the agent hook.

## Claim discipline

`AGENTS.md` pins savings claims to a measured README table: 21–57% on four agent scenarios, 90%+ on repeated JSON arrays and log lines, little on prose. Every public example must name symbols that exist in `headroom/compress.py`. Version-carrying files are synced by `scripts/version-sync.py` and gated by `scripts/verify-versions.py`. Every external PR needs a "Real behavior proof" section with commands and observed output.

The verified demo (10,144 → 1,260 tokens, `FATAL` preserved) is reproducible offline with the one-liner in `AGENTS.md`.

## Risks

1. **Compression is lossy by construction.** The guarantee is that `FATAL`-class anchors survive, not that semantics survive. Anything that routes through it needs its own fidelity check on the failure paths.
2. **`headroom` on PyPI is a different project** — the distribution is `headroom-ai`, the import is `headroom`. A wrong pin silently installs the wrong code.
3. **ML dependency weight**: huggingface, onnx, pytorch, cuda present; `[all]` is a large install.
4. **Proxy is a second network hop** in the request path — latency and one more failure mode.
5. Five-language surface (Python, Rust, TS, plus build glue) is the widest toolchain of the three spines.

## Reuse verdict

**Adopt as a library call inside the OmniRoute `compression/` seam, not as the proxy and not as a wrap.** Use `compress()` directly so the gateway controls ordering. Pin `headroom-ai` by exact version, and set `HEADROOM_OFFLINE=1` in the gateway process. Keep the proxy only as a debugging fallback.
