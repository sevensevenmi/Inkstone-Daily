# Changelog

## v1.0.1 - 2026-12-29

- `free-grant` 返回 `has_received=false` 时，把服务端 `data.grant_check.reason` 写进结果
  （`grant_reason` 字段 + 消息里的「原因：…」），方便判断平台为什么本月没发放。
- 新增 `has_received=false` + `grant_check.reason` 回归；全量 16 个单测（含 5 个子测试）通过。

## v1.0.0 - 2026-11-23

- Initial standalone release.
- Added monthly free-credit claim and status mode.
- Added multi-account isolation, redaction, and balance/package readback.
- Added fake-session regression tests.
- Added Qinglong and GitHub Actions deployment files.
