import json
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

import requests

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import inkstone_daily as ink


class FakeResponse:
    def __init__(self, payload=None, status_code=200):
        self.status_code = status_code
        self.payload = payload
        self.text = json.dumps(payload, ensure_ascii=False) if payload is not None else ""

    def json(self):
        return self.payload


class FakeSession:
    def __init__(self, routes):
        self.routes = {key: list(value) for key, value in routes.items()}
        self.calls = []
        self.headers = {}
        self.trust_env = True

    def _request(self, method, url, **kwargs):
        self.calls.append((method, url, kwargs))
        path = urlsplit(url).path
        responses = self.routes.get((method, path))
        if not responses:
            raise AssertionError("unexpected %s %s" % (method, path))
        return responses.pop(0)

    def get(self, url, **kwargs):
        return self._request("GET", url, **kwargs)

    def post(self, url, **kwargs):
        return self._request("POST", url, **kwargs)

    def close(self):
        pass


def ok(data):
    return FakeResponse({"code": 0, "msg": "success", "data": data})


def account():
    return {"note": "acct", "token": "uaa-token-value", "secrets": ["uaa-token-value"]}


def factory_for(routes):
    sessions = []

    def make():
        session = FakeSession(routes)
        sessions.append(session)
        return session

    make.sessions = sessions
    return make


class FreeGrantCheckTests(unittest.TestCase):
    def test_with_check_already_received_by_next_action(self):
        routes = {
            ("GET", ink.BALANCE_PATH): [ok({"available_credits": 10, "active_package_count": 0})],
            ("GET", ink.PACKAGES_PATH): [ok({"items": [], "total": 0})],
            ("GET", ink.VALIDATE_PATH): [ok({"phone": "13800000000", "is_internal_user": False})],
            ("POST", ink.FREE_GRANT_CHECK_PATH): [ok({"next_action": "none"})],
        }
        factory = factory_for(routes)
        result = ink.check_account(
            account(), base_url="https://example.test", session_factory=factory, with_check=True
        )
        self.assertEqual("ALREADY_CLAIMED", result["result"])
        self.assertTrue(result["ok"])
        self.assertEqual("none", result["grant_check"]["next_action"])
        self.assertEqual("13800000000", result["validate"]["phone"])
        self.assertFalse(any(method == "POST" and url.endswith(ink.FREE_GRANT_PATH) for method, url, _ in factory.sessions[0].calls))

    def test_with_check_phone_missing_is_ineligible(self):
        routes = {
            ("GET", ink.BALANCE_PATH): [ok({"available_credits": 0, "active_package_count": 0})],
            ("GET", ink.PACKAGES_PATH): [ok({"items": [], "total": 0})],
            ("GET", ink.VALIDATE_PATH): [ok({"phone": ""})],
        }
        factory = factory_for(routes)
        result = ink.check_account(
            account(), base_url="https://example.test", session_factory=factory, with_check=True
        )
        self.assertEqual("INELIGIBLE", result["result"])
        self.assertTrue(result["ineligible"])

    def test_with_check_captcha_action_stops_before_claim(self):
        routes = {
            ("GET", ink.BALANCE_PATH): [ok({"available_credits": 0, "active_package_count": 0})],
            ("GET", ink.PACKAGES_PATH): [ok({"items": [], "total": 0})],
            ("GET", ink.VALIDATE_PATH): [ok({"phone": "13800000000"})],
            ("POST", ink.FREE_GRANT_CHECK_PATH): [ok({"next_action": "captcha"})],
        }
        factory = factory_for(routes)
        result = ink.check_account(
            account(), base_url="https://example.test", session_factory=factory, with_check=True
        )
        self.assertEqual("CAPTCHA_REQUIRED", result["result"])
        self.assertFalse(result["claim_request_sent"])

    def test_with_check_grant_action_proceeds_to_claim_and_readback(self):
        routes = {
            ("GET", ink.BALANCE_PATH): [
                ok({"available_credits": 0, "active_package_count": 0}),
                ok({"available_credits": 10, "active_package_count": 1}),
            ],
            ("GET", ink.PACKAGES_PATH): [
                ok({"items": [], "total": 0}),
                ok({"items": [{"name": "每月免费基础包", "status": "active"}], "total": 1}),
            ],
            ("GET", ink.VALIDATE_PATH): [ok({"phone": "13800000000"})],
            ("POST", ink.FREE_GRANT_CHECK_PATH): [ok({"next_action": "grant"})],
            ("POST", ink.FREE_GRANT_PATH): [ok({"has_received": True})],
        }
        factory = factory_for(routes)
        result = ink.check_account(
            account(), base_url="https://example.test", session_factory=factory, with_check=True
        )
        self.assertEqual("GRANTED", result["result"])
        self.assertEqual(10, result["balance_after"])

    def test_with_check_failure_is_tolerated(self):
        routes = {
            ("GET", ink.BALANCE_PATH): [ok({"available_credits": 10, "active_package_count": 0})],
            ("GET", ink.PACKAGES_PATH): [ok({"items": [], "total": 0})],
            ("GET", ink.VALIDATE_PATH): [requests.ConnectionError("boom")],
            ("POST", ink.FREE_GRANT_CHECK_PATH): [ok({"next_action": "grant"})],
            ("POST", ink.FREE_GRANT_PATH): [ok({"has_received": True})],
            ("GET", ink.BALANCE_PATH + "x",): [],
        }
        # 第二次余额/套餐回读
        routes[("GET", ink.BALANCE_PATH)] = [
            ok({"available_credits": 10, "active_package_count": 0}),
            ok({"available_credits": 10, "active_package_count": 0}),
        ]
        routes[("GET", ink.PACKAGES_PATH)] = [
            ok({"items": [], "total": 0}),
            ok({"items": [], "total": 0}),
        ]
        factory = factory_for(routes)
        result = ink.check_account(
            account(), base_url="https://example.test", session_factory=factory, with_check=True
        )
        # validate 失败被记录，但流程继续到 free-grant（has_received=true 但回读未变化 => CLAIMED）
        self.assertEqual("CLAIMED", result["result"])


if __name__ == "__main__":
    unittest.main()
