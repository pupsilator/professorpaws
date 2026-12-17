"""Run from the repo with python run_checks.py (requires requests and Node)."""
import asyncio
import os
from pathlib import Path
import secrets
import sys
import tempfile

from aiohttp.test_utils import TestServer


async def main():
    root = Path(__file__).resolve().parent
    os.chdir(root)
    token = "123456:" + secrets.token_urlsafe(30)
    os.environ.update(BOT_TOKEN=token, TEST_MODE="true", WEBHOOK_URL="", ADMIN_IDS="",
                      ADMIN_KEY="", PAWS_TEST_TOKEN=token, NO_PROXY="127.0.0.1")
    import bot
    import db

    failed = []
    with tempfile.TemporaryDirectory() as tmp:
        db.DB_PATH = Path(tmp) / "checks.db"
        db.init_db()
        async with TestServer(bot.build_web_app(None), host="127.0.0.1") as server:
            os.environ["PAWS_TEST_PORT"] = str(server.port)
            for script in [root / "_validate_content.py", *sorted(root.glob("test*.py"))]:
                print(f"Running {script.name} at {server.make_url('/')}", flush=True)
                worker = await asyncio.create_subprocess_exec(sys.executable, "-X", "utf8", str(script))
                try:
                    code = await asyncio.wait_for(worker.wait(), timeout=90)
                except TimeoutError:
                    worker.kill()
                    code = await worker.wait()
                if code:
                    failed.append(script.name)
    if failed:
        raise SystemExit("Failed: " + ", ".join(failed))
    print("All checks passed")


if __name__ == "__main__":
    asyncio.run(main())
