<div align="center">

# 🖋️ Inkstone Daily

**書生·端硯每月免費墨點 · 多帳號 · 伺服器端回讀**

[简体中文](../README.md) · [English](README.en.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Português (BR)](README.pt-BR.md)

**目前版本：** v1.0.0

</div>

> 本專案永久免費。禁止付費包裝、搬運引流、冒充作者，或使用作者收款碼製造官方授權假象。詳見 [NOTICE.md](../NOTICE.md)。

## 功能

領取書生·端硯每月免費墨點，並在領取前後讀取餘額與墨點包，確認是否真正到帳。

```text
GET  /api/tokenplan/v1/credits/balance
GET  /api/tokenplan/v1/credits/packages
POST /api/tokenplan/v1/users/free-grant
```

`status` 模式只讀，不會發送領取請求。

## 快速開始

```powershell
python -m pip install -r requirements.txt
$env:INKSTONE_TOKEN = "uaa-token-或-Cookie"
python inkstone_daily.py
```

多帳號使用 `INKSTONE_TOKENS`，每行一個帳號：

```text
主號|uaa-token=...
小號|Bearer ...
```

## 結果

- `GRANTED`：領取後餘額或墨點包有變化
- `CLAIMED`：服務端 `has_received=true`
- `ALREADY_CLAIMED`：本月已領
- `INELIGIBLE`：未綁定手機號
- `AUTH_FAILED`：登入態失效
- `READBACK_UNCONFIRMED`：無法確認到帳

## GitHub Actions

加入 `INKSTONE_TOKENS` 或 `INKSTONE_TOKEN` Secret，手動執行一次。定時為北京時間 08:17。

## 隱私

禁止提交 Token、Cookie、手機號、日誌或含帳號資訊的截圖。

## 支持

<p align="center">
  <img src="../assets/donate-wechat.png" width="240" alt="微信讚賞碼" />
  &nbsp;&nbsp;
  <img src="../assets/donate-alipay.jpg" width="240" alt="支付寶收款碼" />
</p>

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <img alt="Star history" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
</a>
