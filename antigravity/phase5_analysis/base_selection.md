# BASE Selection

## Rule applied
Highest mean of 15 dims, then lowest integration surface. Only repos that can serve as the *spine* (routing + budget + context + runtime + evidence) qualify. Specialist skills, memory layers, and review tools are libraries, not spines.

## Candidate spines
| repo | total | lang | licence | can host others? |
|--|--:|--|--|--|
| cheaper-inference/OmniRoute | 7.60 | TS | MIT | Yes — gateway is the natural chokepoint for quota+compression |
| router-for-me/CLIProxyAPI | 7.87 | Go | MIT | Yes — binary daemon, OpenAI-compatible, 9k forks |
| sandbaseai/sandbase-harness | 7.60 | TS | Apache-2.0 | Yes — runtime with sessions/sandbox/creds/audit/MCP bridge |
| headroomlabs-ai/headroom | 8.33 | Py | Apache-2.0 | No — compression library, but must sit inside the gateway |
| openlit/openlit | 8.13 | TS | Apache-2.0 | No — sidecar observability |
| OrchestratorInc/agent-orchestrator | 7.67 | TS | Apache-2.0 | Partial — supervises fleets, owns no model path |

## Decision
**BASE = cheaper-inference/OmniRoute**, with **router-for-me/CLIProxyAPI** as the Go transport underneath it.

Why: the Antigravity requirement is *unlimited free tokens*. That is a routing+quota+budget problem, so the spine must own the model path. OmniRoute already carries the free-tier catalogue (465 entries / 34 pools), 22 routing strategies, and auto-fallback; CLIProxyAPI supplies the hardened multi-account transport and provider wire formats. headroom hooks in as the compression stage on that same path, which is the only place compression can actually save spend.

## Rejected as BASE
- headroom — highest score, but a library cannot route.
- haystack — mature, yet Python-framework-shaped and duplicates the gateway.
- sandbase-harness — strong, kept as the *runtime* tier instead (sessions/sandbox/audit), because folding it into the gateway would couple transport to sandboxing.

## Conflict flags found during interop probing
- Licence split: OmniRoute/CLIProxyAPI MIT vs headroom/sandbase/openlit/orchestrator Apache-2.0 — Apache inbound into MIT outbound is fine, but the reverse (MIT code into an Apache core) must be tracked per-file.
- Two gateways = two configs, two dashboards, double health surface. Must be one entrypoint (CLIProxyAPI listens, OmniRoute decides).
- ELv2 outlier: `mksglu/context-mode` is source-available, not OSI — usable, not forkable into the core.
