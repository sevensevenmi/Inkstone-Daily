<div align="center">

# 🖋️ Inkstone Daily

**Monthly free Inkstone credits · multi-account · server-side readback**

[简体中文](../README.md) · [English](README.en.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Português (BR)](README.pt-BR.md)

**Current version:** v1.0.0

</div>

> This project is free. Resale, paywalling, impersonation, or using the
> author's donation QR codes as official authorization is prohibited. See
> [NOTICE.md](../NOTICE.md).

## What it does

The script claims the monthly free Inkstone credits and verifies the result by
reading balance and credit packages before and after the request.

```text
GET  /api/tokenplan/v1/credits/balance
GET  /api/tokenplan/v1/credits/packages
POST /api/tokenplan/v1/users/free-grant
```

`status` mode never sends the claim request.

## Quick start

```powershell
python -m pip install -r requirements.txt
$env:INKSTONE_TOKEN = "uaa-token-or-cookie"
python inkstone_daily.py
```

Multi-account input uses `INKSTONE_TOKENS`, one account per line:

```text
main|uaa-token=...
second|Bearer ...
```

## Results

- `GRANTED`: balance or package changed after the claim
- `CLAIMED`: server returned `has_received=true`
- `ALREADY_CLAIMED`: already received this month
- `INELIGIBLE`: phone number is not bound
- `AUTH_FAILED`: expired token or cookie
- `READBACK_UNCONFIRMED`: no trustworthy post-state was observed

## GitHub Actions

Add `INKSTONE_TOKENS` or `INKSTONE_TOKEN` as a repository secret and run the
workflow manually once. The scheduled run is at 08:17 Asia/Shanghai.

## Privacy

Never commit tokens, cookies, phone numbers, logs, or screenshots containing
account data.

## Donation

<p align="center">
  <img src="../assets/donate-wechat.png" width="240" alt="WeChat donation QR" />
  &nbsp;&nbsp;
  <img src="../assets/donate-alipay.jpg" width="240" alt="Alipay donation QR" />
</p>

## Star Trail

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <img alt="Star history" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
</a>
