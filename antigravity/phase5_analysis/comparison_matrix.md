# Cross-Repository Comparison

Three deep-dived repos across 10 structural dimensions. Zero dependency overlap between any pair.

| dimension | CLIProxyAPI | OmniRoute | headroom |
|--|--|--|--|
| primary_language | Go | Markdown | Python |
| total_loc | 980,764 | 7,839,991 | 821,429 |
| total_files | 2,730 | 30,659 | 2,908 |
| stars | 59,010 | 88,837 | 80,143 |
| ml_framework | - | - | huggingface, onnx, pytorch |
| has_tests | 1 | 1 | 1 |
| has_docker | 1 | 1 | 1 |
| license | MIT | MIT | Apache-2.0 |
| entry_points | .github/scripts/refresh-model-catalogs.sh, Dockerfile, docker-build.sh, examples/plugin/Makefile | .husky/commit-msg, .husky/pre-commit, .husky/pre-push, Dockerfile | .devcontainer/Dockerfile, .devcontainer/post-create.sh, .github/actions/release-slack-notification/build_payload.py, .github/scripts/pr-health-labels.py |
| config_format | toml | json | toml |

## Read of the table

- **Languages are disjoint** (Go / TS-dominant / Python) — no shared toolchain, so each stays in its native runtime and the merge is process-boundary, not source-level.
- **All three ship tests and a Dockerfile** — the capability floor is uniform; differentiators are elsewhere.
- **Only headroom carries ML frameworks** (huggingface, onnx, pytorch) — the one component whose install weight is not free.
- **OmniRoute is ~8x the file count and ~8x the LOC of either other repo** — integration centre of gravity, pin rather than vendor.
- **Zero dependency overlap** — no version-conflict reconciliation needed across tiers.
- **Licences are MIT / MIT / Apache-2.0** — compatible one-way; ELv2 components stay plugins.
