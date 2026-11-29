# Analysis Report

## Finding 1 — "unlimited free tokens" is a solved routing problem, not a subscription
Four independent repos attack it from different angles (OmniRoute pools, freellmapi aggregation, 9router fan-out, free-claude-code shims). The capability is real and MIT-licensed; the only hard part is ordering and fallback, which OmniRoute already implements. Evidence: all four live, all pushed within 48 h, all >32k stars.

## Finding 2 — compression is the highest-leverage single component
headroom scored 8.33 (top of 44) and ships PyPI + npm + an HF model. Compressing the prompt before the provider call is the only place spend is actually reduced; doing it client-side saves nothing on the wire. Counter-case: lossy compression can drop a needed line, which is why the byte-exact anchor guarantee matters and must be tested.

## Finding 3 — the ecosystem is converging on the same five tiers
sandbase-harness, Citadel, agent-orchestrator, orca and ruflo all independently grew transport + runtime + orchestration + evidence tiers. Convergent design is a signal the tiering is correct, and a warning that naive stacking duplicates work (see REJECT of Orca).

## Finding 4 — licence hygiene is the main merge risk
MIT core + Apache-2.0 tiers is compatible one-way only. `context-mode` is ELv2 (source-available) and must stay a plugin. Without per-file SPDX headers the merged tree becomes unauditable.

## Gaps
- No repo offers verifiable *free-tier accounting*; codeburn is the closest and only measures, not limits.
- Nothing enforces "never send secrets to a free provider" end-to-end — failproofai covers paths/env locally, not egress.
- Linux-native depth is thin across the rising set (most are Electron/desktop-first).

## Finding 5 — phase 4 was resumed and closed; the three named repos were deep-read
`phase4_deep_dive/` was 0 bytes while phases 1/2/3/5/6 were populated, so phase 5's BASE decision had no code evidence under it. Fixed: all three repos `base_selection.md` names were cloned shallow and analysed (`_structure.json`, `_deps.json`, `_impls.jsonl`, `_analysis.md` each), plus `deep_dive_summary.md`. Findings 1–4 above now rest on read code, not README claims.

## Finding 6 — the three repos are not interchangeable; only two are spines
OmniRoute and CLIProxyAPI can host other components. headroom cannot — it scored highest (8.33) but must live inside a gateway. Treating it as a third spine would put compression on the wrong side of dispatch. Comparison matrix: `comparison_matrix.json` (3 repos × 10 dimensions, zero dependency overlap).

## Finding 7 — the most portable artifact is a written invariant, not code
CLIProxyAPI `AGENTS.md` line 54 fixes payload configuration as the final semantic barrier in every executor, applied exactly once, with mandatory regression tests. This ordering is what makes retry/fallback safe; copy the rule even if the Go code is never used.

## Gap closure status
- Free-tier accounting — still open. OmniRoute counts usage, nothing verifies an external provider's quota.
- Egress secret scanning — still open.
- Linux-native service depth — partially closed: all three ship Dockerfiles; none ships a systemd unit.
