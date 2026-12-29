<div align="center">

<sub><strong>L0NE-6 · DAILY SIGNAL</strong></sub>

# 🖋️ Inkstone Daily

**书生·端砚每月免费墨点领取，多账号隔离，余额与墨点包双回读，并输出统一 SUMMARY。**

> 当前版本：**v1.0.1**（2026-12-29） · 核心能力：月度免费额度、只读 status、服务端回读、结构化输出

[简体中文](README.md) · [English](docs/README.en.md) · [繁體中文](docs/README.zh-Hant.md) · [日本語](docs/README.ja.md) · [한국어](docs/README.ko.md) · [Português (BR)](docs/README.pt-BR.md)

<img src="https://img.shields.io/github/v/release/L0NE-6/Inkstone-Daily?style=for-the-badge&label=Release&color=2ea44f&logo=github" alt="Release" />
<img src="https://img.shields.io/github/stars/L0NE-6/Inkstone-Daily?style=for-the-badge&label=Stars&color=FFC75F&logo=github" alt="Stars" />
<img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20Qinglong-4EAA25?style=for-the-badge&logo=linux&logoColor=white" alt="Platform" />
<img src="https://img.shields.io/github/license/L0NE-6/Inkstone-Daily?style=for-the-badge&label=License&color=F472B6" alt="License" />
<a href="https://github.com/L0NE-6/Inkstone-Daily/releases"><img src="https://img.shields.io/badge/Download-Releases-2ea44f?style=for-the-badge&logo=github" alt="Download" /></a>

[🚫 使用边界](#usage-policy) · [✨ 30 秒速览](#overview) · [🧭 这是什么](#what-is-this) · [🔁 协议](#protocol) · [🔑 凭据](#credentials) · [🚀 本地](#local) · [🐧 青龙](#qinglong) · [☁️ Actions](#actions) · [⌨️ CLI](#cli-output) · [🧾 结果码](#result-codes) · [✅ 成功判据](#success) · [🧪 测试](#tests) · [🧱 设计原则](#design) · [🔒 隐私](#privacy) · [📁 目录](#layout) · [📦 版本](#release) · [⚠️ 免责声明](#disclaimer) · [☕ 赞赏](#donate) · [💬 反馈与 Star](#feedback)

</div>

---

<a id="usage-policy"></a>
## 🚫 使用边界与转载声明

> [!IMPORTANT]
> **官方版本永久免费。** 未经作者书面许可，禁止付费包装、搬运引流、冒充作者，或使用作者身份与二维码制造官方授权假象。

本项目仓库、脚本、部署说明和 Release 下载始终免费公开。未经作者明确书面许可，禁止将其包装为付费资源、内部版、独家版、会员权益、收费课程、付费部署或包更新服务；禁止搬运到其他账号、群组、频道、网盘、电商或付费平台进行涨粉、截流、倒卖和引流。

如需商业合作、品牌授权、联合分发或使用作者名义提供付费服务，请先取得作者明确书面授权。完整规则见 [NOTICE.md](NOTICE.md)。

---

<a id="overview"></a>
## ✨ 30 秒速览

| 维度 | 说明 |
| :--- | :--- |
| **做什么** | 领取书生·端砚每月免费墨点，并回读余额、墨点包和领取状态。 |
| **输入** | `INKSTONE_TOKENS` 多账号或 `INKSTONE_TOKEN` 单账号，支持 Cookie 或 `uaa-token`。 |
| **输出** | 每账号一行 JSON，最后输出 `SUMMARY` JSON，便于统一调度。 |
| **部署** | Windows、Linux、青龙面板、GitHub Actions。 |
| **依赖** | Python 3.9+，仅 `requests`。 |
| **成功判据** | `has_received=true`，或领取前后余额/墨点包出现可验证变化。 |

---

<a id="what-is-this"></a>
## 🧭 这是什么

Inkstone 的免费权益是每月一次墨点额度。脚本先读取余额和墨点包，再判断本月是否已领；未领取时才提交 `free-grant`。

脚本支持两种模式：

- `claim`：默认模式，按需领取并回读。
- `status` / `--status`：只读取余额和套餐，不发送领取请求。

每个账号独立处理，单账号失败不会阻断其他账号。

---

<a id="protocol"></a>
## 🔁 协议、工作原理与回读

默认控制台为 `https://discovery.intern-ai.org.cn`，鉴权头为 `Authorization: Bearer <uaa-token>`。

```text
GET  /api/tokenplan/v1/credits/balance
GET  /api/tokenplan/v1/credits/packages?status=all&page=1&page_size=50
POST /api/tokenplan/v1/users/free-grant
```

执行顺序：

```text
读取 balance
  → 读取 packages
  → has_received=true：本月已领，跳过写请求
  → 可领取：POST free-grant
  → 再读 balance + packages
  → 比较额度/套餐变化
  → 输出账号结果与 SUMMARY
```

未绑定手机号返回 `-15900` 时分类为 `INELIGIBLE`；token 或 Cookie 失效分类为 `AUTH_FAILED`；请求成功但余额和套餐均无变化时分类为 `READBACK_UNCONFIRMED`。

---

<a id="credentials"></a>
## 🎯 任务中心与 `--with-check`

端砚 Token Plan 官方任务中心只有「每月免费墨点」1 项，脚本已完整覆盖。`--with-check` 会在领取前追加官方首页同款预检：

- `GET /api/tokenplan/v1/users/validate`：手机号未绑定 → `INELIGIBLE`
- `POST /api/tokenplan/v1/users/free-grant-check`：`next_action=none` → `ALREADY_CLAIMED`；`captcha` → `CAPTCHA_REQUIRED`
- 其余情况继续走 `free-grant` → 余额/墨点包双回读


## 🔑 凭据与环境变量

| 变量 | 必填 | 说明 |
| :--- | :---: | :--- |
| `INKSTONE_TOKENS` | 二选一 | 多账号，每行 `备注\|uaa-token` 或直接填 Cookie/token |
| `INKSTONE_TOKEN` | 二选一 | 单账号 |
| `INKSTONE_BASE_URL` | 否 | 覆盖控制台根地址，只接受无凭据、无查询串的 HTTP(S) URL |

支持的输入形式：

```text
主号|uaa-token=xxxxx
小号|Bearer xxxxx
xxxxx
```

也可以粘贴完整 Cookie。脚本会提取所需的 `uaa-token`。

---

<a id="local"></a>
## 🚀 本地快速开始

```bash
python -m pip install -r requirements.txt
```

单账号：

```text
INKSTONE_TOKEN=uaa-token=xxxxx
```

多账号：

```text
INKSTONE_TOKENS=
主号|uaa-token=xxxxx
小号|uaa-token=yyyyy
```

只读检查：

```bash
python inkstone_daily.py status
python inkstone_daily.py --status
```

领取：

```bash
python inkstone_daily.py
```

---

<a id="qinglong"></a>
## 🐧 青龙面板

```bash
pip3 install requests
```

1. 上传 `inkstone_daily.py`。
2. 设置 `INKSTONE_TOKENS` 或 `INKSTONE_TOKEN`。
3. 创建任务，命令使用青龙运行器。

```text
task inkstone_daily.py
```

建议每天运行一次，脚本会自行判断本月是否已领取。

---

<a id="actions"></a>
## ☁️ GitHub Actions

工作流位于 [`.github/workflows/inkstone.yml`](.github/workflows/inkstone.yml)，包含测试任务和运行任务。

- `push` 命中脚本、测试或工作流时执行测试。
- `workflow_dispatch` 手动运行。
- `schedule` 每天 UTC `17 0 * * *`，即北京时间 08:17。
- 未配置凭据时输出中性跳过提示。
- 运行日志上传为 `inkstone-report` artifact。

Secrets：`INKSTONE_TOKENS` 或 `INKSTONE_TOKEN`。

---

<a id="cli-output"></a>
## ⌨️ CLI 与输出

| 命令 | 作用 |
| :--- | :--- |
| `python inkstone_daily.py` | 领取模式 |
| `python inkstone_daily.py status` | 只读查询 |
| `python inkstone_daily.py --status` | 只读查询 |

每个账号输出一行紧凑 JSON，包含结果码、是否成功、余额、套餐、领取前后变化和脱敏说明。最后一行是 `{"result":"SUMMARY", ...}`，包含账号数、成功数、失败数、是否只读和整体状态。

---

<a id="result-codes"></a>
## 🧾 结果码

| 结果 | 含义 |
| :--- | :--- |
| `GRANTED` | 领取后余额或墨点包发生可验证变化 |
| `CLAIMED` | 服务端 `has_received=true` 确认已领取 |
| `ALREADY_CLAIMED` | 本月此前已领，幂等成功 |
| `AVAILABLE` | status 模式确认当前可领 |
| `INELIGIBLE` | 未绑定手机号 |
| `AUTH_FAILED` | token 或 Cookie 失效 |
| `READBACK_UNCONFIRMED` | 请求成功，但余额与套餐均无法确认变化 |
| 退出码 `0` | 汇总无失败 |
| 退出码 `1` | 至少一个账号失败 |
| 退出码 `2` | 配置错误，仍会输出 SUMMARY |

---

<a id="success"></a>
## ✅ 成功判据

满足任一条件即可确认：

- 服务端 `has_received=true`。
- 领取前后余额增加。
- 领取前后出现新的有效墨点包或套餐变化。

HTTP 200、接口返回成功字段或写请求被接受，单独出现都不构成成功。没有可验证变化时必须输出 `READBACK_UNCONFIRMED`。

---

<a id="tests"></a>
## 🧪 测试

```bash
python -m unittest discover -s tests -v
python -m py_compile inkstone_daily.py
git diff --check
```

现有 10 项离线测试覆盖正常领取与双回读、已领取跳过、`has_received=true` 确认、未绑定手机号、鉴权失败、status 只读、多账号隔离与输出脱敏、HTTP/JSON/网络错误分类、Cookie 与 base URL 校验、配置错误 SUMMARY。

---

<a id="design"></a>
## 🧱 设计原则

- **只读模式独立**：status 永不提交写请求。
- **双回读**：余额与墨点包分别读取，避免单字段误判。
- **幂等优先**：已领取直接跳过。
- **账号隔离**：每账号独立输出结果。
- **结构化日志**：单行 JSON + 最终 SUMMARY，便于调度器解析。
- **严格配置**：base URL 禁止内嵌凭据、查询串或 fragment。

---

<a id="privacy"></a>
## 🔒 隐私与数据边界

仓库不包含真实账号、Token、Cookie、手机号、设备号或本机路径。日志对敏感字段做脱敏；提交 Issue 时请提供脱敏后的请求阶段、结果码和回读证据。

---

<a id="layout"></a>
## 📁 目录结构

```text
Inkstone-Daily/
├── .github/workflows/inkstone.yml
├── assets/
├── docs/
├── tests/test_inkstone_daily.py
├── inkstone_daily.py
├── CHANGELOG.md
├── LICENSE
├── NOTICE.md
├── THIRD_PARTY_NOTICES.md
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

<a id="release"></a>
## 📦 版本与发布

- 当前版本：`v1.0.1`（2026-12-29）。
- 历史版本保留在 [Releases](https://github.com/L0NE-6/Inkstone-Daily/releases)。
- 每次实质更新单独发布，包含源码包、单文件脚本与 `SHA256SUMS.txt`。
- 变更记录见 [CHANGELOG.md](CHANGELOG.md)。

---

<a id="disclaimer"></a>
## ⚠️ 免责声明

本项目用于个人学习与合法自动化实践。活动规则、资格和接口由平台决定；使用者应自行确认账号、服务条款和部署环境，并承担误配置、凭据泄露或服务策略变化带来的风险。

---

<a id="donate"></a>
## ☕ 支持与投喂：微信与支付宝赞赏码

脚本完全免费，赞赏纯自愿，不影响任何功能。

<p align="center">
  <img src="assets/donate-wechat.png" width="260" alt="微信赞赏码" />
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <img src="assets/donate-alipay.jpg" width="260" alt="支付宝收款码" />
</p>

<p align="center"><sub>微信支付（左） · 支付宝（右）</sub></p>

> [!WARNING]
> 收款码仅用于向作者自愿赞赏。任何第三方以代下载、代部署、内部资源、会员群或官方授权为由收费，均与作者无关。

---

<a id="feedback"></a>
## 💬 反馈与贡献：Star History

- [Issues](https://github.com/L0NE-6/Inkstone-Daily/issues)
- [Pull Requests](https://github.com/L0NE-6/Inkstone-Daily/pulls)
- [Releases](https://github.com/L0NE-6/Inkstone-Daily/releases)

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date&theme=light" />
    <img alt="Inkstone Daily Star History" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date&theme=light" />
  </picture>
</a>

<div align="center">

[⭐ Star](https://github.com/L0NE-6/Inkstone-Daily) · [🍴 Fork](https://github.com/L0NE-6/Inkstone-Daily/fork) · L0NE-6 · DAILY SIGNAL

</div>
