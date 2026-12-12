import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from infra_api_security_kit import create_app
from infra_api_security_kit.cli import build_parser
from infra_api_security_kit.config import SecuritySettings


def test_security_headers():
    app = create_app(SecuritySettings(enable_docs=False))
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.headers["X-Content-Type-Options"] == "nosniff"
        assert "frame-ancestors" in response.headers["Content-Security-Policy"]
        assert response.headers["Strict-Transport-Security"].startswith("max-age=")
        assert client.get("/docs").status_code == 404


def test_body_too_large():
    app = create_app(SecuritySettings(max_body_bytes=10))
    with TestClient(app) as client:
        response = client.post(
            "/protected", content=b"x" * 100, headers={"content-type": "application/json"}
        )
        assert response.status_code == 413


def test_cors_wildcard_credentials_rejected():
    with pytest.raises(ValidationError):
        SecuritySettings(cors_origins=["*"], cors_allow_credentials=True)


def test_cors_preflight_allowlist():
    app = create_app(SecuritySettings(cors_origins=["https://app.example.com"]))
    with TestClient(app) as client:
        response = client.options(
            "/health",
            headers={"Origin": "https://app.example.com", "Access-Control-Request-Method": "GET"},
        )
        assert response.status_code == 200
        assert response.headers["access-control-allow-origin"] == "https://app.example.com"


def test_cli_defaults():
    args = build_parser().parse_args([])
    assert args.port == 8080
    assert args.enable_docs is False
