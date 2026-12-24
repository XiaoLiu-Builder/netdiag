"""Core network checks for netdiag. Pure standard library, graceful degradation."""
from __future__ import annotations

import socket
import time
import urllib.error
import urllib.request
from typing import Optional


def split_target(target: str) -> tuple[str, Optional[int]]:
    """Split ``host:port`` into ``(host, port)``. Port stays None if absent."""
    if ":" in target:
        host, port = target.rsplit(":", 1)
        return host, int(port)
    return target, None


def dns_lookup(host: str) -> dict:
    try:
        infos = socket.getaddrinfo(host, None)
        ips = sorted({info[4][0] for info in infos})
        return {"host": host, "ips": ips, "error": None}
    except OSError as exc:
        return {"host": host, "ips": [], "error": str(exc)}


def check_tcp(host: str, port: int, timeout: float = 2.0) -> dict:
    start = time.monotonic()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return {
                "host": host,
                "port": port,
                "reachable": True,
                "elapsed_ms": round((time.monotonic() - start) * 1000, 1),
                "error": None,
            }
    except OSError as exc:
        return {
            "host": host,
            "port": port,
            "reachable": False,
            "elapsed_ms": round((time.monotonic() - start) * 1000, 1),
            "error": str(exc),
        }


def check_http(url: str, timeout: float = 5.0) -> dict:
    start = time.monotonic()
    req = urllib.request.Request(url, headers={"User-Agent": "netdiag/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {
                "url": url,
                "status": resp.status,
                "final_url": resp.geturl(),
                "elapsed_ms": round((time.monotonic() - start) * 1000, 1),
                "error": None,
            }
    except urllib.error.HTTPError as exc:
        return {
            "url": url,
            "status": exc.code,
            "final_url": url,
            "elapsed_ms": round((time.monotonic() - start) * 1000, 1),
            "error": None,
        }
    except OSError as exc:
        return {
            "url": url,
            "status": None,
            "final_url": None,
            "elapsed_ms": round((time.monotonic() - start) * 1000, 1),
            "error": str(exc),
        }
