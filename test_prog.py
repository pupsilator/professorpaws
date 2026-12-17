"""Test programming lessons + code checking."""
import hashlib
import hmac
import json
import time
import urllib.parse

import requests
import os

BOT_TOKEN = os.environ["PAWS_TEST_TOKEN"]
BASE = f"http://127.0.0.1:{int(os.environ['PAWS_TEST_PORT'])}"
UID = 777000000 + (int(time.time()) % 100000)


def init_data(uid):
    user = json.dumps({"id": uid, "first_name": "Кодер", "username": "coder"}, ensure_ascii=False, separators=(",", ":"))
    f = {"auth_date": str(int(time.time())), "query_id": "AAcode", "user": user}
    dcs = "\n".join(f"{k}={v}" for k, v in sorted(f.items()))
    sec = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    f["hash"] = hmac.new(sec, dcs.encode(), hashlib.sha256).hexdigest()
    return urllib.parse.urlencode(f)


def call(path, body):
    r = requests.post(f"{BASE}/api/{path}", json=body, timeout=20)
    return r.status_code, r.json()


init = init_data(UID)

st, prof = call("profile", {"initData": init})
print("profile:", st, "programming dirs:", [k for k in prof["directions"] if k in ("python", "rust", "cpp")])
assert st == 200

# python lesson 0 free
st, les = call("lesson", {"initData": init, "direction": "python", "index": 0})
print("python lesson 0:", st, "locked:", les.get("locked"), "cards:", len(les["lesson"]["cards"]),
      "quiz:", len(les["lesson"]["quiz"]), "code:", len(les["lesson"].get("code", [])))
assert st == 200 and les["locked"] is False
assert les["lesson"]["quiz"][0].get("answer") is None, "answers leaked!"
code_task = les["lesson"]["code"][0]
assert "expected_output" not in code_task, "expected output leaked!"

# run correct code
st, res = call("run-code", {"initData": init, "direction": "python", "index": 0,
                            "task_index": 0, "code": 'print("Привет")'})
print("run correct:", st, res)
assert st == 200 and res["ok"] is True

# run wrong code
st, res = call("run-code", {"initData": init, "direction": "python", "index": 0,
                            "task_index": 0, "code": 'print("nope")'})
print("run wrong:", st, "ok:", res.get("ok"), "error?", bool(res.get("error")))
assert res["ok"] is False

# blocked code
st, res = call("run-code", {"initData": init, "direction": "python", "index": 0,
                            "task_index": 0, "code": 'import os\nprint("x")'})
print("blocked:", res.get("runner"))
assert res["ok"] is False and res["runner"] == "blocked"

# locked programming lesson
st, les = call("lesson", {"initData": init, "direction": "python", "index": 1})
print("python lesson 1 locked:", les.get("locked"))
assert les["locked"] is True

# test pay unlocks
st, pay = call("create-invoice", {"initData": init, "plan": "month", "direction": "python"})
print("pay:", st, pay.get("test"))
st, les = call("lesson", {"initData": init, "direction": "python", "index": 1})
assert les["locked"] is False
print("unlocked after pay: OK")

# rust/cpp static fallback
st, res = call("run-code", {"initData": init, "direction": "rust", "index": 0,
                            "task_index": 0, "code": 'fn main() { println!("Привет!"); }'})
assert st == 200 and (res["ok"] is True or (res["runner"] == "static" and res["ok"] is None)), res
print("rust runner:", res.get("runner"), "ok:", res.get("ok"))
st, res = call("run-code", {"initData": init, "direction": "cpp", "index": 0,
                            "task_index": 0, "code": '#include <iostream>\nint main(){ std::cout << "Hello!"; return 0; }'})
assert st == 200 and (res["ok"] is True or (res["runner"] == "static" and res["ok"] is None)), res
print("cpp runner:", res.get("runner"), "ok:", res.get("ok"))

print("\nPROGRAMMING TESTS PASSED")
