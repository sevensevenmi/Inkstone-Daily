<div align="center">

# 🖋️ Inkstone Daily

**Inkstone 月次無料クレジット · 複数アカウント · サーバー側再確認**

[简体中文](../README.md) · [English](README.en.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Português (BR)](README.pt-BR.md)

**現在のバージョン：** v1.0.0

</div>

> 本プロジェクトは無料です。有料販売、転載、作者の偽装、公式認可を誤認させる行為は禁止です。詳細は [NOTICE.md](../NOTICE.md) を参照してください。

## 機能

毎月の無料クレジットを取得し、取得前後の残高とクレジットパッケージを比較して到着を確認します。

`status` モードは読み取り専用で、claim リクエストを送信しません。

## クイックスタート

```powershell
python -m pip install -r requirements.txt
$env:INKSTONE_TOKEN = "uaa-token または Cookie"
python inkstone_daily.py
```

複数アカウントは `INKSTONE_TOKENS` に 1 行 1 アカウントで設定します。

## 主な結果

- `GRANTED`: 残高またはパッケージが増加
- `CLAIMED`: サーバーが `has_received=true` を返した
- `ALREADY_CLAIMED`: 今月は取得済み
- `INELIGIBLE`: 電話番号未連携
- `AUTH_FAILED`: 認証切れ

## プライバシー

Token、Cookie、電話番号、ログ、アカウント情報を含む画像をコミットしないでください。

## サポート

<p align="center">
  <img src="../assets/donate-wechat.png" width="240" alt="WeChat donation QR" />
  &nbsp;&nbsp;
  <img src="../assets/donate-alipay.jpg" width="240" alt="Alipay donation QR" />
</p>

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <img alt="Star history" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
</a>
