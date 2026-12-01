# Bifrost gateway — local install and dashboard auth

Working notes for running [Bifrost](https://docs.getbifrost.ai) as a local AI gateway on
`127.0.0.1:8101`. Everything here was executed and verified on this host; the traps in
"Traps" cost real time and are the reason this file exists.

## Why the pinned version

Bifrost's npm wrapper (`@maximhq/bifrost`) downloads a separate `bifrost-http` transport
binary per version. **v2.7.0 SIGSEGVs on this host.** v2.6.0 is pinned in every command
below via `BIFROST_TRANSPORT_VERSION=v2.6.0` (the `v` prefix is required).

## Layout (durable paths — never `/tmp`)

| Path | Purpose |
|---|---|
| `/home/x1/.local/share/bifrost-svc` | install root, `setup-token`, `bifrost.log` |
| `/home/x1/.local/share/bifrost-svc/app` | `-app-dir`: `config.db`, `config.json` |
| `/home/x1/.cache/bifrost/v2.6.0/bin/bifrost-http` | pinned transport binary |
| `/home/x1/.config/systemd/user/bifrost-gateway.service` | user unit |

Port 8101: 8080, 8090 and 8081 were already taken.

## Install

```bash
npm install -g @maximhq/bifrost@1.6.3 --prefix /home/x1/.local/share/bifrost-svc
mkdir -p /home/x1/.cache/bifrost/v2.6.0/bin
# first run fetches the transport; keep the copy it downloads at the path above
export BIFROST_TRANSPORT_VERSION=v2.6.0
```

## Setup token

A fresh instance has **no admin account**. The first admin creation must prove operator
control by presenting the setup token. It is accepted as a literal value, `env.VAR`, or
`vault.path` in `auth_config.setup_token`, or via the `BIFROST_SETUP_TOKEN` env var. It is
never persisted or logged.

```bash
openssl rand -hex 32 > /home/x1/.local/share/bifrost-svc/setup-token
chmod 600 /home/x1/.local/share/bifrost-svc/setup-token
```

## Config file

`config.json` in `-app-dir` is a **seed that is reconciled into SQLite at startup**
(see `deployment-guides/config-json/source-of-truth`). That reconciliation is why a
runtime-only change is silently undone on the next restart: on boot the file-backed
section is re-applied. So the file must carry the *complete* auth block, not just the
credentials.

`/home/x1/.local/share/bifrost-svc/app/config.json`:

```json
{
  "auth_config": {
    "setup_token": "<contents of setup-token file>",
    "is_enabled": true,
    "admin_username": { "value": "admin", "type": "plain_text" },
    "admin_password": { "value": "<password>", "type": "plain_text" }
  },
  "client_config": { "log_retention_days": 7 }
}
```

Field facts, from the config API itself rather than guesswork:

- `admin_username` / `admin_password` are **objects** of shape `{ "value", "type" }`.
- **`is_enabled: true` is the switch.** Supplying credentials alone leaves
  `is_auth_enabled: false` and the API reports `auth_type: "none"` forever.
- `log_retention_days` must be `>= 1` on any config write, or the PUT is rejected.

## Enabling auth (runtime)

Same block over the API, with the setup token in a header:

```bash
TOK=$(cat /home/x1/.local/share/bifrost-svc/setup-token)
curl -X PUT http://127.0.0.1:8101/api/config \
  -H "X-Bifrost-Setup-Token: $TOK" -H 'content-type: application/json' \
  -d "{\"client_config\":{\"log_retention_days\":7},\"auth_config\":{\"setup_token\":\"$TOK\",\"is_enabled\":true,\"admin_username\":{\"value\":\"admin\",\"type\":\"plain_text\"},\"admin_password\":{\"value\":\"$PW\",\"type\":\"plain_text\"}}}"
```

The dashboard equivalent is Workspace → Config → Security → *Password protect
dashboard*, paste the setup token, Save. No restart is needed for the runtime change.

Password policy: **≥12 chars, upper, lower, digit, special.**

## Verify

```bash
curl -s http://127.0.0.1:8101/api/session/is-auth-enabled
# {"auth_type":"password","is_auth_enabled":true,"setup_required":false,...}

curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8101/api/config          # 401
curl -s -o /dev/null -w '%{http_code}\n' -u 'admin:PASS' http://127.0.0.1:8101/api/config  # 200
curl -s -X POST http://127.0.0.1:8101/api/session/login \
  -H 'content-type: application/json' -d '{"username":"admin","password":"PASS"}'   # {"message":"Login successful"}
```

Login sets a 30-day `token` cookie. Wrong password → 401. API auth is Basic or
`Authorization: Bearer <session token>`.

## systemd unit

`/home/x1/.config/systemd/user/bifrost-gateway.service`:

```ini
[Unit]
Description=Bifrost AI gateway (local, 127.0.0.1:8101)
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=/home/x1/.local/share/bifrost-svc
Environment=BIFROST_SETUP_TOKEN=<token>
Environment=BIFROST_TRANSPORT_VERSION=v2.6.0
ExecStart=/home/x1/.cache/bifrost/v2.6.0/bin/bifrost-http -port 8101 -host 127.0.0.1 -app-dir /home/x1/.local/share/bifrost-svc/app -log-level warn
Restart=on-failure
RestartSec=5
StandardOutput=append:/home/x1/.local/share/bifrost-svc/bifrost.log
StandardError=append:/home/x1/.local/share/bifrost-svc/bifrost.log

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now bifrost-gateway.service
```

## Traps

1. **Credentials without `is_enabled` are inert.** The PUT returns
   `configuration updated successfully`, `admin_username` even shows up in
   `GET /api/config`, and auth stays `none`. The switch is `is_enabled`.
2. **`config.json` without `is_enabled` un-enables auth on every restart.** The boot
   reconciliation re-applies the file; keep the flag in the file.
3. **Wrong field names also return success.** `auth_kind` / `auth_credentials` and
   `basic_auth_username` / `basic_auth_password` are accepted and ignored. Only
   `admin_username` / `admin_password` (as `{value,type}`) take effect.
4. **`/api/session/setup` is not admin creation.** It returns `{"expires_at":...}` for
   any body; it is the login step.
5. **`sqlite3`/`strings` hunting misleads.** There is no admin table; the admin lives in
   `auth_config`, and `config.db` only holds the reconciled result.
6. **`/api/auth/login` does not exist** (405). It is `/api/session/login`.
7. **v2.7.0 SIGSEGVs** — pin v2.6.0.

## References

- <https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth>
- <https://docs.getbifrost.ai/deployment-guides/config-json/source-of-truth>
