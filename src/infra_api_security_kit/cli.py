"""CLI for infra-api-security-kit."""

from __future__ import annotations

import argparse

import uvicorn

from . import __version__
from .app import create_app
from .config import SecuritySettings


def build_parser():
    p = argparse.ArgumentParser(
        prog="infra-api-security-kit",
        description="Run the hardened FastAPI starter.",
    )
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8080)
    p.add_argument(
        "--cors-origin", action="append", default=[], help="allowed CORS origin (repeatable)"
    )
    p.add_argument("--enable-docs", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    settings = SecuritySettings(
        cors_origins=args.cors_origin or ["http://localhost:3000"],
        enable_docs=args.enable_docs,
    )
    uvicorn.run(create_app(settings), host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
