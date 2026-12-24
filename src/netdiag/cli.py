"""Command-line interface for netdiag."""
from __future__ import annotations

import argparse
import json
import sys
from typing import Optional

from . import __version__
from .core import check_http, check_tcp, dns_lookup, split_target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="netdiag",
        description="DNS / TCP / HTTP connectivity checks, offline-friendly and fail-safe.",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("dns", help="Resolve a host to IP addresses.").add_argument("host")
    tcp = sub.add_parser("tcp", help="Check a TCP port, host:port or host --port N.")
    tcp.add_argument("target")
    tcp.add_argument("--port", type=int)
    http = sub.add_parser("http", help="Check an HTTP(S) URL.")
    http.add_argument("url")
    rep = sub.add_parser("report", help="DNS + TCP 80/443 summary for a host.")
    rep.add_argument("host")

    parser.add_argument("--version", action="version", version=f"netdiag {__version__}")
    return parser


def _emit(payload: dict, as_json: bool) -> None:
    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for key, value in payload.items():
            print(f"  {key}: {value}")


def main(argv: Optional[list[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "dns":
        _emit(dns_lookup(args.host), args.json)
        return 0

    if args.command == "tcp":
        host, port = split_target(args.target)
        port = port or args.port
        if port is None:
            print("Provide a port (host:port or --port).", file=sys.stderr)
            return 2
        _emit(check_tcp(host, port), args.json)
        return 0

    if args.command == "http":
        _emit(check_http(args.url), args.json)
        return 0

    if args.command == "report":
        payload = {"host": args.host, "dns": dns_lookup(args.host),
                   "tcp": [check_tcp(args.host, p) for p in (80, 443)]}
        _emit(payload, args.json)
        return 0

    return 0
