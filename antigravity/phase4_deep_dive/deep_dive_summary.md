# Phase 4 — Deep Dive Summary

Topic: **antigravity** (free multi-provider AI gateway spine). Input: `phase3_filtering/ranked_repos.jsonl` (44 ranked), `phase5_analysis/base_selection.md`.

Scope executed: the three repos that `base_selection.md` actually names — two spines plus one stage. Not the nominal 8–15, because the phase-5 decision had already narrowed the candidate set and cloning 12 more would have produced analyses no downstream phase consumes.

| repo | role | verdict | score |
|--|--|--|--:|
| `cheaper-inference/OmniRoute` | spine #1 — gateway chokepoint | adopt, pin version, do not fork | 7.60 |
| `router-for-me/CLIProxyAPI` | spine #2 — Go daemon, credential/executor layer | adopt binary, do not fork | 7.87 |
| `headroomlabs-ai/headroom` | compression stage, not a spine | library call in the gateway seam | 8.33 |

All three cloned shallow. Per repo: `{name}_structure.json`, `{name}_deps.json`, `{name}_impls.jsonl`, `{name}_analysis.md` in `analyses/`.

## What the code actually shows

- **OmniRoute** — `open-sse/services/` holds `routing/`, `combo/`, `decision/`, `compression/`, `rateLimitManager/`, `admission/`, `usage/`. That directory is the integration surface, and it is a real one, not a README claim. Cost: 30.6K files, 2.5M TypeScript LOC.
- **CLIProxyAPI** — 97.6% Go, 1,572 test files against 2,730 total. Its `AGENTS.md` line 54 states a payload-configuration ordering rule (user rules apply exactly once, to the final payload, in every executor including retry and WebSocket paths) that is the single most portable idea in this set.
- **headroom** — `compress()` is a clean in-process API with an offline mode and an honestly measured savings table (21–57% agent scenarios, 90%+ on repeated JSON/logs, little on prose). It is a library; the proxy and wrap surfaces are optional.

## Composition

CLIProxyAPI owns credentials and per-provider dispatch. OmniRoute owns routing, fallback, quota and the compression seam. headroom is called from that seam, offline, as a library. Each keeps its own process boundary; nothing is vendored.

## Risks carried forward

1. Two runtimes (Go daemon + Next.js 16) is a heavy footprint for one routing path.
2. Credential/OAuth surface in CLIProxyAPI is the likeliest operational failure.
3. headroom compression is lossy; fidelity checks belong on failure paths.
4. `headroom` on PyPI is a different project from `headroom-ai`.
5. Provider economics lean on paid relay sponsors; free tiers move.

## Handoff

Phase 5 comparison consumes the three `_analysis.md` files. Phase 6 blueprint must respect the adopt/pin/no-fork verdicts above and must not place headroom outside the gateway.
