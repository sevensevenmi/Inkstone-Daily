<div align="center">

<sub><strong>L0NE-6 · DAILY SIGNAL</strong></sub>

# 🖋️ Inkstone Daily

**书生·端砚每月免费墨点 · 多账号 · 服务端余额与套餐双回读**

> 当前版本：**v1.0.0**（2026-11-23）

[简体中文](README.md) · [English](docs/README.en.md) · [繁體中文](docs/README.zh-Hant.md) · [日本語](docs/README.ja.md) · [한국어](docs/README.ko.md) · [Português (BR)](docs/README.pt-BR.md)

🖋️ 每月免费墨点 · ✅ 幂等领取 · 📊 余额/套餐双回读 · 🔐 uaa-token · 🐧 青龙友好 · ☁️ GitHub Actions

<img src="https://img.shields.io/github/v/release/L0NE-6/Inkstone-Daily?style=for-the-badge&label=Release&color=2ea44f&logo=github" />
<img src="https://img.shields.io/github/stars/L0NE-6/Inkstone-Daily?style=for-the-badge&label=Stars&color=FFC75F&logo=github" />
<img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/License-MIT-F472B6?style=for-the-badge" />

[✨ 速览](#-30-秒速览) · [🚀 青龙部署](#-青龙部署) · [☁️ Actions](#-github-actions) · [🔧 环境变量](#-环境变量) · [🚫 使用边界](#usage-policy) · [✦ 星轨](#-星轨-star-trail)

</div>

---

<a id="usage-policy"></a>
## 🚫 使用边界与转载声明

> [!IMPORTANT]
> **官方版本永久免费。** 未经作者书面许可，禁止付费包装、搬运引流、冒充作者，或使用作者身份与二维码制造官方授权假象。

禁止把本仓库、脚本、部署说明或 Release 包装成付费资源、内部版、独家版、会员权益、收费课程、代部署服务或包更新服务；禁止搬运到其他账号、群组、频道、网盘、电商和付费平台进行涨粉、截流、倒卖或引流。完整规则见 **[NOTICE.md](NOTICE.md)**。

---

## ✨ 30 秒速览

| 维度 | 说明 |
| :--- | :--- |
| **做什么** | 领取书生·端砚每月免费墨点，并回读余额、套餐和领取状态。 |
| **输入** | 浏览器控制台 `uaa-token`，可粘贴完整 Cookie 或只填 token。 |
| **输出** | 每账号单行 JSON + 最终 SUMMARY JSON，可直接接入统一调度器。 |
| **部署** | Windows / Linux / 青龙面板 / GitHub Actions。 |
| **依赖** | Python 3.9+，仅 `requests`。 |
| **成功判据** | `has_received=true`，或领取前后余额/墨点包出现可验证变化。 |

## 🔍 协议说明

脚本使用端砚控制台 TokenPlan 接口：

```text
GET  /api/tokenplan/v1/credits/balance
GET  /api/tokenplan/v1/credits/packages?status=all&page=1&page_size=50
POST /api/tokenplan/v1/users/free-grant
```

- 鉴权：`Authorization: Bearer <uaa-token>`
- 默认控制台：`https://discovery.intern-ai.org.cn`
- `status` 模式只读取余额和套餐，不发送 `free-grant`
- 已领取时跳过写请求
- 未绑定手机号 `-15900` 明确标记 `INELIGIBLE`

协议来源和许可证边界见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

---

## 🚀 青龙部署

1. 上传 `inkstone_daily.py`
2. 设置环境变量 `INKSTONE_TOKENS` 或 `INKSTONE_TOKEN`
3. 创建定时任务，命令使用青龙运行器：`task inkstone_daily.py`

```bash
pip3 install requests
```

建议每天运行一次；脚本会自行判断本月是否已领。

---

## ☁️ GitHub Actions

1. Fork 或 Import 到自己的账号
2. 在 **Settings → Secrets and variables → Actions** 添加 `INKSTONE_TOKENS` 或 `INKSTONE_TOKEN`
3. 打开 Actions，手动运行一次
4. 查看 `inkstone-report` artifact

内置工作流在 UTC `17 0 * * *`（北京时间 08:17）运行。

---

## 🔧 环境变量

| 变量 | 必填 | 说明 |
| :--- | :---: | :--- |
| `INKSTONE_TOKENS` | 二选一 | 多账号，每行 `备注\|uaa-token` 或直接填 Cookie/token |
| `INKSTONE_TOKEN` | 二选一 | 单账号 |
| `INKSTONE_BASE_URL` | ⬜ | 覆盖控制台根地址 |

支持以下输入形式：

```text
主号|uaa-token=xxxxx
小号|Bearer xxxxx
xxxxx
```

---

## ⌨️ 命令行

```bash
python inkstone_daily.py
python inkstone_daily.py status
python inkstone_daily.py --status
```

- 默认：领取模式
- `status` / `--status`：只读查询

---

## ✅ 成功与失败分类

| 结果 | 含义 |
| :--- | :--- |
| `GRANTED` | 领取后余额或套餐发生变化 |
| `CLAIMED` | 服务端 `has_received=true` 已确认 |
| `ALREADY_CLAIMED` | 本月已领，幂等成功 |
| `AVAILABLE` | status 模式确认当前可领 |
| `INELIGIBLE` | 未绑定手机号 |
| `AUTH_FAILED` | token/Cookie 失效 |
| `READBACK_UNCONFIRMED` | 请求成功但无法确认到账 |

---

## 🔒 隐私说明

本仓库不包含任何真实账号、Token、Cookie、手机号、设备号或本机路径。请勿提交运行日志、认证文件或含账号信息的截图。

---

## 📁 目录结构

```text
Inkstone-Daily/
├── .github/workflows/inkstone.yml
├── assets/
├── docs/
├── tests/test_inkstone_daily.py
├── inkstone_daily.py
├── requirements.txt
├── pyproject.toml
├── CHANGELOG.md
├── NOTICE.md
├── THIRD_PARTY_NOTICES.md
├── LICENSE
└── README.md
```

---

## 📦 版本与发布

每个实质更新单独发 Release，历史版本保留；Release 包含完整源码包、单文件脚本和 `SHA256SUMS.txt`。

---

## ⚠️ 免责声明

本项目用于个人学习和合法的个人自动化。活动规则、资格和接口由平台决定，请遵守对应服务条款。

---

## ☕ 支持与投喂

<p align="center">
  <img src="assets/donate-wechat.png" width="260" alt="微信赞赏码" />
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <img src="assets/donate-alipay.jpg" width="260" alt="支付宝收款码" />
</p>

> 收款码仅用于向作者自愿赞赏。第三方以代下载、代部署、内部资源或会员群为由收费，均与作者无关。

---

## 💬 反馈与贡献

- [提交 Issue](https://github.com/L0NE-6/Inkstone-Daily/issues)
- [发起 Pull Request](https://github.com/L0NE-6/Inkstone-Daily/pulls)

反馈时请提供脱敏后的请求/响应字段和回读证据，不要上传真实凭据。

---

## ✦ 星轨 Star Trail

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
    <img alt="Inkstone Daily Star Trail" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
  </picture>
</a>

<div align="center">
  <sub>L0NE-6 · DAILY SIGNAL &nbsp;|&nbsp; 点个 <b>Star</b>，让下一轮自动化有迹可循 ✨</sub>
</div>
