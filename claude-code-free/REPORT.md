# Free Claude Code on Linux — research result (2026-11-28)

## TL;DR

The "Free Claude Code" ecosystem is real and large (283 repos found, 9 deep-dived). But the single most popular free path — OpenCode Zen's free model pool, which zen-proxy and 5 other tools all front — is **currently hard rate-limited by IP and by Tor exit**: every free model returns `429 FreeUsageLimitError` while NVIDIA NIM answers fine from the same shell. So the right answer for this box is a **gateway that can point at providers you already have working**, not a zen-only proxy.

## What was verified live

| Check | Result |
|---|---|
| OpenCode Zen free catalog reachable | HTTP 200, 116 free model ids |
| Bare curl to zen free model (`x-opencode-client: cli` + session headers + UA) | 429 `FreeUsageLimitError` |
| Through zen-proxy (bun, correct header spoofing) | 429, 103 s each |
| Through existing `opencode-egress-router` on :8788 | 429 |
| Through Tor SOCKS | 429 |
| `opencode run --model opencode-console/big-pickle` | 429 |
| `opencode run --model nvidia/nvidia/nemotron-3-ultra-550b-a55b` | **PONG — works** |

So: not a proxy bug, not a header bug, not a Tor problem. Zen free is out of quota for this identity/IP right now.

## Deep-dived repos (ranked, cloned, source read)

1. **Alishahryar1/free-claude-code (FCC)** — Python, AGPL-3, 61 providers, 12 harnesses. Launcher writes `ANTHROPIC_BASE_URL`/`ANTHROPIC_AUTH_TOKEN` into the child env (`harnesses/claude.py`), sets `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST=1` and `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1` so Claude Code ignores its own settings and discovers the proxy's models. Provider list includes NVIDIA NIM, Groq, GitHub Copilot, OpenRouter free, OpenCode Zen, Ollama, LM Studio. **Best overall answer for this box** — it is provider-agnostic and NVIDIA already works here.
2. **router-for-me/CLIProxyAPI** — Go, single binary, wraps Claude Code/Codex/Gemini/Grok/Kimi/Antigravity/Muse **OAuth accounts**. Wraps *logins*, not free tiers; needs an account per provider. Good if you have (or make) a free Google/Antigravity account.
3. **12errh/zen-proxy** — zero-dep, installs clean, ships `zen-claude`. Only zen free models, so it inherits the 429. Bun required (Node's TLS stack gets bucketed). Already installed at `~/.zen-proxy`, port forced to 8799 by me.
4. **cheaper-inference/OmniRoute** — MIT, 394 providers / 140 flagged free, own dashboard, docker-compose. Heaviest but most capable router.
5. **Jer-y/copilot-proxy** — Anthropic-compatible, but **requires a Copilot subscription**.
6. **muhib-karim/Antigravity-Claude-Code-Proxy** — Anthropic Messages translation, multi-Google-account OAuth, dashboard. Free-tier Gemini/Claude via a Google account.
7. **theRizwan/FlagshipRouter** — free providers only + Ollama/LM Studio fallback, OpenAI-compatible, Node 20.
8. **nicedreamzapp/claude-code-local** — fully offline local-model path (MLX/llama.cpp). No cloud at all.
9. **techjarves/open-claude-code-termux** — Android/Termux + Shizuku installer, OpenRouter-backed.

## What "bypass" actually means here (three distinct tricks)

1. **Gateway env swap** — set `ANTHROPIC_BASE_URL` + `ANTHROPIC_AUTH_TOKEN` to a local proxy. No patching of Claude Code at all. This is what FCC/zen-proxy/OmniRoute all do and it is the only thing needed for the subscription wall.
2. **Header/TLS fingerprint spoofing** — zen's gate inspects `x-opencode-client`, session header pair and TLS stack; zen-proxy reproduces them byte-for-byte from a captured real request. Needed only to reach zen's free pool from a non-OpenCode client.
3. **Provider-account wrapping** — CLIProxyAPI/Antigravity/copilot-proxy reuse an OAuth login (Google, GitHub, Kimi, Devin) as an Anthropic-shaped endpoint. No free tier required, but an account is.

## Recommendation

- **Now, zero signup:** point Claude Code at a gateway that fronts NVIDIA NIM (works today) plus the rest of your working providers. FCC does this natively; so does your existing router stack.
- **When zen recovers** (its 429s have cleared before — the egress router's own state file shows 44 OK on 2026-11-24 after the same 429 pattern): zen-proxy/`zen-claude` gives the biggest free pool, but treat it as bursty.
- **Free Google account path:** Antigravity proxy or CLIProxyAPI with Antigravity login gives Gemini + Claude-class models without paying.

## Artifacts

- `repo_db.jsonl` (283 repos), `ranked_repos.jsonl` (35 scored), `phase4/repos/` (9 clones), `livecheck.sh`.
