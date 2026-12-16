"""Second test pass: test-mode payment grant + unlock + legal pages."""
import hashlib
import hmac
import json
import time
import urllib.parse

import requests

import os
from pathlib import Path

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
if not BOT_TOKEN and Path(".env").exists():
    for line in Path(".env").read_text(encoding="utf-8").splitlines():
        if line.startswith("BOT_TOKEN="):
            BOT_TOKEN = line.split("=", 1)[1].strip()
            break
BASE = "http://localhost:8080"
USER_ID = 999000000 + (int(time.time()) % 900000)


def make_init_data(user_id: int) -> str:
    user = json.dumps({"id": user_id, "first_name": "РўРµСЃС‚2", "username": "test2"},
                      ensure_ascii=False, separators=(",", ":"))
    fields = {"auth_date": str(int(time.time())), "query_id": "AAHtest2", "user": user}
    dcs = "\n".join(f"{k}={v}" for k, v in sorted(fields.items()))
    secret = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    fields["hash"] = hmac.new(secret, dcs.encode(), hashlib.sha256).hexdigest()
    return urllib.parse.urlencode(fields)


def call(path, body):
    r = requests.post(f"{BASE}/api/{path}", json=body, timeout=15)
    return r.status_code, r.json()


init_data = make_init_data(USER_ID)

st, prof = call("profile", {"initData": init_data})
assert st == 200 and prof["subscribed"] is False
print("start: not subscribed OK")

# lesson 1 locked
st, les = call("lesson", {"initData": init_data, "direction": "ege", "index": 1})
assert les["locked"] is True
print("lesson 1 locked OK")

# test payment -> access granted
st, pay = call("create-invoice", {"initData": init_data, "plan": "month", "direction": "ege"})
print("create-invoice:", st, pay)
assert st == 200 and pay.get("test") is True

st, prof = call("profile", {"initData": init_data})
assert prof["subscribed"] is True
print("after test payment: subscribed =", prof["subscribed"], "| days:", prof["subscription"]["days_left"])
assert prof["subscription"]["days_left"] == 30

# lesson 1 unlocked now
st, les = call("lesson", {"initData": init_data, "direction": "ege", "index": 1})
assert les["locked"] is False
print("lesson 1 unlocked OK")

# complete it
qs = les["lesson"]["quiz"]
for qi in range(len(qs)):
    call("answer", {"initData": init_data, "direction": "ege", "index": 1, "q_index": qi, "picked": 1})
st, done = call("complete", {"initData": init_data, "direction": "ege", "index": 1})
print("complete:", done)
assert st == 200

# legal pages
for path in ("/offer", "/privacy"):
    r = requests.get(BASE + path, timeout=10)
    print(path, "->", r.status_code, len(r.text), "bytes")
    assert r.status_code == 200

print("\nPASS 2 OK")

