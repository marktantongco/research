# Phase 3 - Scoring

Scored 44 repos on 15 dims (1-10). >=8.4 BASE, >=7.6 ADOPT, >=6.9 ADAPT, else INVESTIGATE.

| # | repo | st | lic | total | capability | verdict |
|--:|--|--:|--|--:|--|--|
| 1 | `headroomlabs-ai/headroom` | 80143 | Apache-2.0 | 8.33 | context compression layer, byte-exact FATAL-line survival, PyPI+npm, HF model | ADOPT |
| 2 | `openlit/openlit` | 3092 | Apache-2.0 | 8.13 | OTel observability+evals+guardrails+cost, self-host Apache | ADOPT |
| 3 | `deepset-ai/haystack` | 27050 | Apache-2.0 | 8.0 | mature orchestration framework | ADOPT |
| 4 | `router-for-me/CLIProxyAPI` | 59010 | MIT | 7.87 | quota-multiplex: proxies many CLI accounts, OpenAI/Gemini/Claude/Grok-compatible, Go daemon | ADOPT |
| 5 | `OrchestratorInc/agent-orchestrator` | 14921 | Apache-2.0 | 7.67 | agent fleet supervision, branch/CI/review hygiene | ADOPT |
| 6 | `cheaper-inference/OmniRoute` | 88837 | MIT | 7.6 | free-tier catalog 465 entries/34 pools, 22 routing strategies, RTK+Caveman compression, auto-fallback | ADOPT |
| 7 | `FailproofAI/failproofai` | 9820 | NOASSERTION | 7.6 | harness enforcement/observability, prevents rm -rf & .env leaks | ADOPT |
| 8 | `sandbaseai/sandbase-harness` | 642 | Apache-2.0 | 7.6 | local-first runtime: sessions, sandbox, memory, creds, audit, MCP bridge | ADOPT |
| 9 | `tigerless-labs/agent-memory` | 4321 | MIT | 7.53 | markdown SSOT + sqlite cache, boundary-triggered writes, path answers | ADAPT |
| 10 | `mksglu/context-mode` | 34298 | NOASSERTION | 7.47 | keeps tool output out of context window, 11 agents, local usage data (ELv2) | ADAPT |
| 11 | `Inebrio/Routerly` | 111 | AGPL-3.0 | 7.4 | explainable routing policies + governance/budgets/audit | ADAPT |
| 12 | `SethGammon/Citadel` | 932 | MIT | 7.33 | operating layer: routing, repo state, safeguards, evidence/handoffs | ADAPT |
| 13 | `Graphify-Labs/graphify` | 150463 | Apache-2.0 | 7.27 | knowledge graph over codebase+docs+SQL | ADAPT |
| 14 | `EverMind-AI/EverOS` | 13940 | Apache-2.0 | 7.2 | portable local-first memory runtime, cross-assistant | ADAPT |
| 15 | `sno-ai/sno-station` | 1022 | Apache-2.0 | 7.2 | usage-limit failover between harnesses; corrections become rules | ADAPT |
| 16 | `jgravelle/jcodemunch-mcp` | 2858 | NOASSERTION | 7.2 | symbol-level code retrieval MCP | ADAPT |
| 17 | `decolua/9router` | 32633 | MIT | 7.07 | unlimited-free AI coding router, provider fan-out | ADAPT |
| 18 | `thedotmack/claude-mem` | 118360 | Apache-2.0 | 7.0 | persistent cross-session context capture | ADAPT |
| 19 | `topoteretes/cognee` | 33407 | Apache-2.0 | 7.0 | memory platform, graph+vector memory pipelines | ADAPT |
| 20 | `alibaba/open-code-review` | 54325 | Apache-2.0 | 7.0 | battle-tested review at Alibaba scale | ADAPT |
| 21 | `getagentseal/codeburn` | 11866 | MIT | 7.0 | token/spend tracking per provider | ADAPT |
| 22 | `tashfeenahmed/freellmapi` | 55043 | MIT | 6.93 | 87 free providers, 10.1B tokens/mo aggregation | ADAPT |
| 23 | `addyosmani/agent-skills` | 119099 | MIT | 6.93 | production-grade engineering skills | ADAPT |
| 24 | `AetherAI3/Unlimited-Context-LLM` | 53 | Apache-2.0 | 6.87 | billion-token disk pool as virtual attention memory | INVESTIGATE |
| 25 | `Agenta-AI/agenta` | 4918 | NOASSERTION | 6.67 | prompt/agent build+eval workspace | INVESTIGATE |
| 26 | `zilliztech/memsearch` | 2907 | MIT | 6.67 | unified memory layer | INVESTIGATE |
| 27 | `open-multi-agent/open-multi-agent` | 7069 | MIT | 6.53 | self-hosted TS runtime, durable API | INVESTIGATE |
| 28 | `open-multi-agent/open-multi-agent` | 7069 | MIT | 6.53 | self-hosted TS runtime, durable API | INVESTIGATE |
| 29 | `Egonex-AI/Understand-Anything` | 93275 | MIT | 6.47 | code→teaching graphs | INVESTIGATE |
| 30 | `wshobson/agents` | 42694 | MIT | 6.47 | plugin/agent/skill/command bundles | INVESTIGATE |
| 31 | `stablyai/orca` | 129564 | MIT | 6.4 | fleet of coding agents runner | INVESTIGATE |
| 32 | `niuwoai/willdeep-cli` | 266 | NOASSERTION | 6.4 | Rust resident runtime for terminal/browser/phone | INVESTIGATE |
| 33 | `Alishahryar1/free-claude-code` | 71816 | NOASSERTION | 6.33 | routes Claude Code/Codex/Antigravity to free backends | INVESTIGATE |
| 34 | `ruvnet/ruflo` | 82084 | MIT | 6.33 | original agent harness, multi-player deploy | INVESTIGATE |
| 35 | `Q00/ouroboros` | 6381 | MIT | 6.33 | self-improving agent OS | INVESTIGATE |
| 36 | `codewhale-hq/Codewhale` | 41180 | MIT | 6.27 | terminal coding agent | INVESTIGATE |
| 37 | `Sev7eEn7/dsh-sieve` | 113 | MIT | 6.27 | context engineering + token optimization plugin | INVESTIGATE |
| 38 | `agentic-os-org/ANOLISA` | 682 | Apache-2.0 | 6.27 | agentic nexus operating layer | INVESTIGATE |
| 39 | `SponsioLabs/Sponsio` | 455 | Apache-2.0 | 6.27 | deterministic safety for probabilistic agents | INVESTIGATE |
| 40 | `desplega-ai/agent-swarm` | 1088 | MIT | 6.13 | company-scale agent swarm OS | INVESTIGATE |
| 41 | `modu-ai/moai-adk` | 1259 | Apache-2.0 | 6.13 | SPEC-driven agentic dev harness | INVESTIGATE |
| 42 | `TokenRhythm/opensquilla` | 7160 | Apache-2.0 | 6.0 | token-efficient agent, same budget | INVESTIGATE |
| 43 | `Gentleman-Programming/gentle-shell` | 2820 | MIT | 5.93 | Pi-native agent workspace | INVESTIGATE |
| 44 | `zhnt/loushang` | 2104 | Apache-2.0 | 5.87 | python AI-native harness | INVESTIGATE |
