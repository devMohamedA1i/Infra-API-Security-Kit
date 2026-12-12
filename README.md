# infra-api-security-kit

Hardened FastAPI starter pre-wired with strict CSP, HSTS, CORS allowlists, request-size caps, and security headers.

Built in Python for DevOps, application security, and backend infrastructure—container-ready, auditable, and tested offline.

## Problem

FastAPI defaults are productive but permissive. This starter makes secure defaults explicit: no wildcard CORS with credentials, no docs in production by default, bounded bodies, and consistent security headers.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Run the starter:

```bash
infra-api-security-kit --cors-origin https://app.example.com --port 8080
```

3. Check headers:

```bash
curl -si localhost:8080/health | head
```

## Architecture

`SecuritySettings` validates CORS origins and credentials. `SecurityHeadersMiddleware` enforces body limits and applies CSP, HSTS, frame, sniffing, referrer, permissions, and COOP headers. Docs/OpenAPI are disabled unless `--enable-docs` is set.

## Usage

```python
from infra_api_security_kit import SecuritySettings, create_app

app = create_app(SecuritySettings(cors_origins=["https://app.example.com"]))
```

CLI flags: `--host`, `--port`, repeated `--cors-origin`, and `--enable-docs`. Settings use the `API_SECURITY_` env prefix.

## License

Apache-2.0. See [LICENSE](LICENSE).
