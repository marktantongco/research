#!/usr/bin/env bash
# Live check: does a bare curl (non-OpenCode client) get through the free-tier gate?
set -uo pipefail
UA='opencode/2.1.4 (linux x64)'
SID=$(cat /proc/sys/kernel/random/uuid)
for m in big-pickle deepseek-v4.1-flash-free mimo-v2.6-flash-free; do
  code=$(curl -s --max-time 45 -o /tmp/lc.json -w '%{http_code}' \
    https://opencode.ai/inference/openai/v1/chat/completions \
    -H 'content-type: application/json' \
    -H 'authorization: Bearer public' \
    -H 'x-opencode-client: cli' \
    -H "x-opencode-session: $SID" \
    -H "x-opencode-session-id: $SID" \
    -H "user-agent: $UA" \
    -d "{\"model\":\"$m\",\"messages\":[{\"role\":\"user\",\"content\":\"say PONG\"}],\"max_tokens\":16,\"stream\":false}")
  echo "$m -> http=$code $(head -c 200 /tmp/lc.json)"
  sleep 3
done
