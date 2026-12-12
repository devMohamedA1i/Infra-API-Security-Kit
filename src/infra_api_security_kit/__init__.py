"""Hardened FastAPI starter with security headers and CORS controls."""

from .app import SECURITY_HEADERS, SecurityHeadersMiddleware, create_app
from .config import SecuritySettings

__version__ = "0.1.0"
__all__ = ["SECURITY_HEADERS", "SecurityHeadersMiddleware", "SecuritySettings", "create_app"]
