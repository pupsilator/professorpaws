"""End-to-end API test with a valid Telegram initData signature."""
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
USER_ID = 999000001


def make_init_data(user_id: int) -> str:
    user = json.dumps({"id": user_id, "first_name": "РўРµСЃС‚", "username": "test_user"},
                      ensure_ascii=False, separators=(",", ":"))
    fields = {
        "auth_date": str(int(time.time())),
        "query_id": "AAHtest",
        "user": user,
    }
    data_check_string = "\n".join(f"{k}={v}" for k, v in sorted(fields.items()))
    secret = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    fields["hash"] = hmac.new(secret, data_check_string.encode(), hashlib.sha256).hexdigest()
    return urllib.parse.urlencode(fields)


def call(path, body):
    r = requests.post(f"{BASE}/api/{path}", json=body, timeout=15)
    try:
        data = r.json()
    except Exception:
        data = r.text
    return r.status_code, data


def main():
    init_data = make_init_data(USER_ID)

    print("1) profile")
    st, prof = call("profile", {"initData": init_data})
    print("   status:", st)
    assert st == 200, prof
    print("   subscribed:", prof["subscribed"], "| plans:", list(prof["plans"]))
    print("   directions:", {k: v["total"] for k, v in prof["directions"].items()})

    print("2) lesson 0 (free)")
    st, lesson = call("lesson", {"initData": init_data, "direction": "oge", "index": 0})
    print("   status:", st, "| locked:", lesson.get("locked"))
    assert st == 200
    quiz = lesson["lesson"]["quiz"]
    print("   cards:", len(lesson["lesson"]["cards"]), "| questions:", len(quiz))
    # answers must NOT be in payload
    for q in quiz:
        assert "answer" not in q and "explain" not in q, "answers leaked to client!"
    print("   answers hidden: OK")

    print("3) answer questions (server-side check)")
    score = 0
    for qi, q in enumerate(quiz):
        st, ans = call("answer", {"initData": init_data, "direction": "oge",
                                  "index": 0, "q_index": qi, "picked": 0})
        assert st == 200, ans
        if ans["correct"]:
            score += 1
        print(f"   q{qi+1}: picked 0 -> correct={ans['correct']} (answer index {ans['answer']})")

    print("4) complete lesson 0")
    st, done = call("complete", {"initData": init_data, "direction": "oge", "index": 0})
    print("   status:", st, "| score:", done.get("score"), "/", done.get("total"),
          "| xp_gain:", done.get("xp_gain"), "| streak:", done.get("streak"))
    assert st == 200

    print("5) lesson 1 must be locked for a free user")
    st, lesson1 = call("lesson", {"initData": init_data, "direction": "oge", "index": 1})
    print("   status:", st, "| locked:", lesson1.get("locked"))
    assert lesson1.get("locked") is True

    print("6) profile after completion")
    st, prof = call("profile", {"initData": init_data})
    d = prof["directions"]["oge"]
    print("   xp:", d["xp"], "| completed:", d["completed"], "/", d["total"], "| streak:", d["streak"])
    assert d["completed"] == 1

    print("7) invalid signature must be rejected")
    tampered = init_data.replace("999000001", "123")
    st, _ = call("profile", {"initData": tampered})
    print("   status:", st)
    assert st == 401

    print("\nALL API TESTS PASSED")


if __name__ == "__main__":
    main()

