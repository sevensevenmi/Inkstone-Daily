<div align="center">

# 🖋️ Inkstone Daily

**Créditos mensais gratuitos do Inkstone · múltiplas contas · confirmação no servidor**

[简体中文](../README.md) · [English](README.en.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Português (BR)](README.pt-BR.md)

**Versão atual:** v1.0.0

</div>

> Este projeto é gratuito. Revenda, paywall, falsidade de autoria ou uso dos QR
> codes de doação como autorização oficial são proibidos. Veja
> [NOTICE.md](../NOTICE.md).

## Função

O script resgata os créditos mensais gratuitos e confirma o resultado lendo o
saldo e os pacotes antes e depois da solicitação.

O modo `status` é somente leitura e não envia o pedido de resgate.

## Início rápido

```powershell
python -m pip install -r requirements.txt
$env:INKSTONE_TOKEN = "uaa-token ou Cookie"
python inkstone_daily.py
```

Para várias contas, use `INKSTONE_TOKENS`, uma conta por linha.

## Resultados

- `GRANTED`: saldo ou pacote aumentou
- `CLAIMED`: servidor retornou `has_received=true`
- `ALREADY_CLAIMED`: já recebido neste mês
- `INELIGIBLE`: telefone não vinculado
- `AUTH_FAILED`: autenticação expirada

## Privacidade

Não faça commit de tokens, cookies, telefones, logs ou imagens com dados da conta.

## Apoio

<p align="center">
  <img src="../assets/donate-wechat.png" width="240" alt="QR de doação WeChat" />
  &nbsp;&nbsp;
  <img src="../assets/donate-alipay.jpg" width="240" alt="QR de doação Alipay" />
</p>

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <img alt="Star history" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
</a>
