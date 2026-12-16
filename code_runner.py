"""
Safe-ish code runner for programming lessons.

Python: executed in a subprocess with isolation and a timeout.
C++/Rust: compiled and executed when a toolchain is available; otherwise a
structural check (required / forbidden tokens) is returned.

Never trust user code. Timeouts and a blocklist are always applied.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile

TIMEOUT = 6

PY_BLOCKLIST = [
    "import os", "import sys", "import subprocess", "import socket", "import shutil",
    "import pathlib", "import ctypes", "import pickle", "import marshal", "import importlib",
    "__import__", "eval(", "exec(", "open(", "compile(", "globals(", "locals(",
    "os.system", "os.popen", "os.remove", "os.rmdir", "shutil.rmtree",
]


def _has_tool(name: str) -> bool:
    return shutil.which(name) is not None


def _run_cmd(cmd, cwd=None, timeout=TIMEOUT, stdin_text=None):
    try:
        p = subprocess.run(
            cmd, cwd=cwd, input=stdin_text if stdin_text is not None else "",
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout,
        )
        return p.returncode, p.stdout or "", p.stderr or ""
    except subprocess.TimeoutExpired:
        return None, "", f"Превышено время выполнения ({timeout} с). Возможно, бесконечный цикл."
    except FileNotFoundError as e:
        return None, "", f"Не найдена программа: {e.filename}"
    except Exception as e:
        return None, "", f"Ошибка запуска: {e}"


def _norm_output(s: str) -> str:
    return "\n".join(line.rstrip() for line in (s or "").replace("\r\n", "\n").strip().split("\n"))


def _static_check(code: str, checks: dict) -> tuple[bool, str]:
    required = (checks or {}).get("required") or []
    forbidden = (checks or {}).get("forbidden") or []
    for token in required:
        if token not in code:
            return False, f"В коде нет обязательного элемента: {token}"
    for token in forbidden:
        if token in code:
            return False, f"В коде не должно быть: {token}"
    return True, ""


def run_python(code: str, expected_output: str, checks: dict | None = None) -> dict:
    lowered = code.lower()
    for bad in PY_BLOCKLIST:
        if bad in lowered:
            return {"ok": False, "output": "", "error": f"Запрещённая конструкция: {bad}", "runner": "blocked"}

    ok, msg = _static_check(code, checks or {})
    if not ok:
        return {"ok": False, "output": "", "error": msg, "runner": "static"}

    with tempfile.TemporaryDirectory() as tmp:
        rc, out, err = _run_cmd([sys.executable, "-I", "-X", "utf8", "-c", code], cwd=tmp)
    if rc is None:
        return {"ok": False, "output": out, "error": err, "runner": "python"}

    if rc != 0:
        return {"ok": False, "output": out, "error": err.strip() or f"Код завершился с ошибкой (код {rc})", "runner": "python"}

    got = _norm_output(out)
    want = _norm_output(expected_output)
    if got == want:
        return {"ok": True, "output": out, "error": "", "runner": "python"}
    return {
        "ok": False,
        "output": out,
        "error": f"Вывод не совпадает.\nОжидалось:\n{want}\nПолучено:\n{got}",
        "runner": "python",
    }


def run_cpp(code: str, expected_output: str, checks: dict | None = None) -> dict:
    ok, msg = _static_check(code, checks or {})
    if not ok:
        return {"ok": False, "output": "", "error": msg, "runner": "static"}
    if not _has_tool("g++"):
        return {"ok": None, "output": "", "error": "", "runner": "static",
                "note": f"Компилятор C++ недоступен в этой среде. Структура кода проверена. Ожидаемый вывод:\n{_norm_output(expected_output)}"}

    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "main.cpp")
        exe = os.path.join(tmp, "main.exe" if os.name == "nt" else "main")
        with open(src, "w", encoding="utf-8") as f:
            f.write(code)
        rc, out, err = _run_cmd(["g++", "-O0", "-std=c++17", src, "-o", exe], cwd=tmp, timeout=20)
        if rc is None:
            return {"ok": False, "output": out, "error": err, "runner": "cpp"}
        if rc != 0:
            return {"ok": False, "output": "", "error": err, "runner": "cpp"}
        rc, out, err = _run_cmd([exe], cwd=tmp)
    if rc is None:
        return {"ok": False, "output": out, "error": err, "runner": "cpp"}
    got = _norm_output(out)
    want = _norm_output(expected_output)
    if rc == 0 and got == want:
        return {"ok": True, "output": out, "error": "", "runner": "cpp"}
    return {"ok": False, "output": out, "error": (err.strip() or f"Вывод не совпадает.\nОжидалось:\n{want}\nПолучено:\n{got}"), "runner": "cpp"}


def run_rust(code: str, expected_output: str, checks: dict | None = None) -> dict:
    ok, msg = _static_check(code, checks or {})
    if not ok:
        return {"ok": False, "output": "", "error": msg, "runner": "static"}
    if not _has_tool("rustc"):
        return {"ok": None, "output": "", "error": "", "runner": "static",
                "note": f"Компилятор Rust недоступен в этой среде. Структура кода проверена. Ожидаемый вывод:\n{_norm_output(expected_output)}"}

    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "main.rs")
        exe = os.path.join(tmp, "main.exe" if os.name == "nt" else "main")
        with open(src, "w", encoding="utf-8") as f:
            f.write(code)
        rc, out, err = _run_cmd(["rustc", "-o", exe, src], cwd=tmp, timeout=30)
        if rc is None:
            return {"ok": False, "output": out, "error": err, "runner": "rust"}
        if rc != 0:
            return {"ok": False, "output": "", "error": err, "runner": "rust"}
        rc, out, err = _run_cmd([exe], cwd=tmp)
    if rc is None:
        return {"ok": False, "output": out, "error": err, "runner": "rust"}
    got = _norm_output(out)
    want = _norm_output(expected_output)
    if rc == 0 and got == want:
        return {"ok": True, "output": out, "error": "", "runner": "rust"}
    return {"ok": False, "output": out, "error": (err.strip() or f"Вывод не совпадает.\nОжидалось:\n{want}\nПолучено:\n{got}"), "runner": "rust"}


RUNNERS = {"python": run_python, "rust": run_rust, "cpp": run_cpp}


def run(language: str, code: str, expected_output: str, checks: dict | None = None) -> dict:
    fn = RUNNERS.get(language)
    if not fn:
        return {"ok": False, "output": "", "error": f"Неподдерживаемый язык: {language}", "runner": "none"}
    return fn(code, expected_output, checks)
