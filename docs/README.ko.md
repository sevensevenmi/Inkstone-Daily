<div align="center">

# 🖋️ Inkstone Daily

**월간 무료 Inkstone 크레딧 · 다중 계정 · 서버 측 재확인**

[简体中文](../README.md) · [English](README.en.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Português (BR)](README.pt-BR.md)

**현재 버전:** v1.0.0

</div>

> 이 프로젝트는 무료입니다. 재판매, 유료화, 작성자 사칭, 공식 승인 오인 행위를 금지합니다. 자세한 내용은 [NOTICE.md](../NOTICE.md)를 확인하세요.

## 기능

매월 무료 크레딧을 받고, 요청 전후 잔액과 크레딧 패키지를 비교해 실제 반영 여부를 확인합니다.

`status` 모드는 읽기 전용이며 claim 요청을 보내지 않습니다.

## 빠른 시작

```powershell
python -m pip install -r requirements.txt
$env:INKSTONE_TOKEN = "uaa-token 또는 Cookie"
python inkstone_daily.py
```

여러 계정은 `INKSTONE_TOKENS`에 한 줄에 하나씩 입력합니다.

## 주요 결과

- `GRANTED`: 잔액 또는 패키지 증가
- `CLAIMED`: 서버가 `has_received=true` 반환
- `ALREADY_CLAIMED`: 이번 달 이미 수령
- `INELIGIBLE`: 전화번호 미연동
- `AUTH_FAILED`: 인증 만료

## 개인정보

Token, Cookie, 전화번호, 로그, 계정 정보가 포함된 이미지를 커밋하지 마세요.

## 지원

<p align="center">
  <img src="../assets/donate-wechat.png" width="240" alt="WeChat donation QR" />
  &nbsp;&nbsp;
  <img src="../assets/donate-alipay.jpg" width="240" alt="Alipay donation QR" />
</p>

<a href="https://star-history.com/#L0NE-6/Inkstone-Daily&Date">
  <img alt="Star history" src="https://api.star-history.com/svg?repos=L0NE-6/Inkstone-Daily&type=Date" />
</a>
