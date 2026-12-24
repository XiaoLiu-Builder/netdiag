<div align="center">

# netdiag

**DNS, TCP port and HTTP connectivity diagnostics from the command line — offline-friendly and fail-safe.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## Why

When a service feels unreachable, you usually work through the same questions: does the
hostname resolve? Is the port open? Does the HTTP endpoint answer? You could open a
handful of tools, but a quick local checklist keeps the diagnosis repeatable.

**netdiag** wraps DNS resolution, TCP connect checks and HTTP(S) reachability in one
small CLI. Every check degrades gracefully: a failure returns a structured result with an
error message instead of a crash, and results can be printed as text or JSON. Pure
standard library, no extra binaries required.

## What you get

```text
$ netdiag dns example.com
  host: example.com
  ips: ['93.184.216.34']
  error: None

$ netdiag tcp example.com:443
  reachable: True
  elapsed_ms: 12
  error: None

$ netdiag report example.com
  dns: {...}
  tcp: [{port: 80, ...}, {port: 443, ...}]
```

- **DNS lookup** — resolve a host to its IP addresses, with a structured error on failure.
- **TCP port check** — connect to `host:port`, report reachability and elapsed time;
  accept `host:port` or `--port N`.
- **HTTP(S) check** — fetch a URL and report the status code and latency; unreachable
  endpoints return an error instead of raising.
- **Host report** — one command that runs DNS plus TCP 80/443 checks for a host.
- **Fail-safe** — every check returns a consistent result shape; network problems surface
  as readable messages, not stack traces.
- **Offline-friendly** — only standard-library sockets and `urllib`; no third-party tools.
- **JSON output** — `--json` emits structured results for scripts and dashboards.

## Quick start

> Requires Python 3.11+.

### Install from source

```bash
git clone https://github.com/XiaoLiu-Builder/netdiag.git
cd netdiag
pip install -e .
```

### Run without installing

```bash
set PYTHONPATH=src
python -m netdiag dns example.com
```

## Commands

| Command | What it does |
|---|---|
| `netdiag dns <host>` | Resolve a host to IP addresses. |
| `netdiag tcp <host:port>` | Check a TCP port (`host:port` or `--port N`). |
| `netdiag tcp <host> --port 443` | Check a TCP port on a named host. |
| `netdiag http <url>` | Check an HTTP(S) URL for reachability and status. |
| `netdiag report <host>` | DNS lookup + TCP 80/443 summary for a host. |
| `netdiag --json <command> ...` | Emit the result as JSON. |

## Result fields

| Field | Meaning |
|---|---|
| `reachable` / `ips` | Whether the TCP port opened / resolved IPs |
| `elapsed_ms` | Check duration in milliseconds |
| `status` | HTTP status code when the endpoint answered |
| `error` | Human-readable failure reason, or `None` |

## Roadmap

- [ ] Ping / ICMP echo and traceroute-style hop walk
- [ ] Batch targets from a file and a summary table
- [ ] DNS record types (MX, TXT, CNAME)
- [ ] TLS certificate expiry check
- [ ] Colored pass/fail output and threshold-based exit codes

## Contributing

Issues and PRs are welcome. Keep the standard-library-first principle: a new hard
dependency needs a good reason.

## License

[MIT](./LICENSE)
