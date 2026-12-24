<div align="center">

# netdiag

**命令行 DNS、TCP 端口与 HTTP 连通性诊断，离线可用、失败优雅降级。**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## 为什么需要

当某个服务看起来不可达时，通常要回答同样几个问题：主机名能解析吗？端口开着吗？HTTP 端点有响应吗？可以打开一堆工具逐个试，但一份可重复的本地检查清单会更高效。

**netdiag** 把 DNS 解析、TCP 连通性检查和 HTTP(S) 可达性封装成一个小型 CLI。每项检查都优雅降级：失败时返回带错误信息的结构化结果，而不是直接崩溃；结果可输出为文本或 JSON。纯标准库，无需额外二进制。

## 功能一览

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

- **DNS 解析** — 将主机名解析为 IP 地址，失败时返回结构化错误。
- **TCP 端口检查** — 连接 `host:port`，报告可达性和耗时；支持 `host:port` 或 `--port N`。
- **HTTP(S) 检查** — 请求 URL，报告状态码和延迟；不可达端点返回错误而不是抛异常。
- **主机报告** — 一条命令完成 DNS 解析 + TCP 80/443 检查。
- **失败安全** — 每项检查返回一致的结果结构；网络问题以可读信息呈现，不抛堆栈。
- **离线友好** — 仅用标准库 socket 和 `urllib`，不依赖第三方工具。
- **JSON 输出** — `--json` 输出结构化结果，便于脚本和看板消费。

## 快速开始

> 需要 Python 3.11+。

### 从源码安装

```bash
git clone https://github.com/XiaoLiu-Builder/netdiag.git
cd netdiag
pip install -e .
```

### 免安装运行

```bash
set PYTHONPATH=src
python -m netdiag dns example.com
```

## 命令说明

| 命令 | 作用 |
|---|---|
| `netdiag dns <host>` | 将主机名解析为 IP 地址。 |
| `netdiag tcp <host:port>` | 检查 TCP 端口（`host:port` 或 `--port N`）。 |
| `netdiag tcp <host> --port 443` | 检查指定主机的 TCP 端口。 |
| `netdiag http <url>` | 检查 HTTP(S) URL 的可达性和状态码。 |
| `netdiag report <host>` | 对主机做 DNS + TCP 80/443 汇总检查。 |
| `netdiag --json <command> ...` | 以 JSON 输出结果。 |

## 结果字段

| 字段 | 含义 |
|---|---|
| `reachable` / `ips` | TCP 端口是否可连 / 解析到的 IP |
| `elapsed_ms` | 检查耗时（毫秒） |
| `status` | 端点响应时的 HTTP 状态码 |
| `error` | 可读的失败原因，或 `None` |

## 路线图

- [ ] Ping / ICMP 回显与类 traceroute 逐跳探测
- [ ] 从文件批量读取目标并输出汇总表
- [ ] DNS 记录类型（MX、TXT、CNAME）
- [ ] TLS 证书有效期检查
- [ ] 彩色通过/失败输出与基于阈值的退出码

## 参与贡献

欢迎提交 Issue 和 PR。请优先保持标准库优先原则：引入新的硬依赖需要充分理由。

## 许可证

[MIT](./LICENSE)
