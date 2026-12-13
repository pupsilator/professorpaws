"""
Professor Paws — Telegram bot + Mini App backend.

One process serves:
  * Telegram bot (polling locally, webhook in production)
  * Mini App static files
  * JSON API for the Mini App (profile, lesson completion, invoices)

Run:
  BOT_TOKEN=... python bot.py
"""

import asyncio
import hashlib
import hmac
import json
import logging
import os
import time
import urllib.parse
from datetime import datetime, timedelta
from pathlib import Path

from aiohttp import web
from telegram import (
    BotCommand,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    LabeledPrice,
    MenuButtonWebApp,
    Update,
    WebAppInfo,
)
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    PreCheckoutQueryHandler,
    filters,
)

import content
import db
import legal
import dashboard
import code_runner

# ============================ CONFIG ============================

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
BOT_USERNAME = os.environ.get("BOT_USERNAME", "profpaws_bot")
PORT = int(os.environ.get("PORT", 8080))
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "").rstrip("/")
WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "profpaws-webhook")
CHANNEL_LINK = os.environ.get("CHANNEL_LINK", "https://t.me/professorkitten")
ADMIN_IDS = {int(x) for x in os.environ.get("ADMIN_IDS", "5550135165").split(",") if x.strip()}
ADMIN_KEY = os.environ.get("ADMIN_KEY", "profpaws-admin")

# Mini App is served by this same server.
# In production set MINI_APP_URL to the public HTTPS URL of this service.
MINI_APP_URL = os.environ.get("MINI_APP_URL", WEBHOOK_URL or f"http://localhost:{PORT}")
if not MINI_APP_URL.endswith("/"):
    MINI_APP_URL += "/"

TEST_MODE = os.environ.get("TEST_MODE", "").lower() in ("true", "1", "yes", "y")

WEBAPP_DIR = Path("webapp")
DATA_DIR = Path("data")

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("profpaws")


# ============================ INIT DATA VERIFICATION ============================

def verify_init_data(init_data: str) -> dict | None:
    """Validate Telegram WebApp initData signature. Returns user dict or None."""
    if not init_data:
        return None
    try:
        parsed = dict(urllib.parse.parse_qsl(init_data, keep_blank_values=True))
    except Exception:
        return None
    received_hash = parsed.pop("hash", None)
    if not received_hash:
        return None
    data_check_string = "\n".join(f"{k}={v}" for k, v in sorted(parsed.items()))
    secret_key = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    computed = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(computed, received_hash):
        return None
    # auth_date freshness: 24h
    try:
        auth_date = int(parsed.get("auth_date", "0"))
    except ValueError:
        return None
    if time.time() - auth_date > 86400:
        return None
    try:
        user = json.loads(parsed.get("user", "{}"))
    except json.JSONDecodeError:
        return None
    if not user.get("id"):
        return None
    return user


def get_user_from_request(user_json: dict) -> dict:
    uid = int(user_json["id"])
    db.upsert_user(uid, user_json.get("username", ""), user_json.get("first_name", ""))
    return user_json


# ============================ BOT HANDLERS ============================

def mini_app_url(user_id: int, direction: str | None = None) -> str:
    return MINI_APP_URL


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    source = None
    if context.args:
        source = context.args[0][:64]
    db.upsert_user(user.id, user.username or "", user.first_name or "", source)

    # Menu button opens the Mini App
    try:
        await context.bot.set_chat_menu_button(
            chat_id=user.id,
            menu_button=MenuButtonWebApp(text="Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL)),
        )
    except Exception as e:
        logger.warning("menu button failed: %s", e)

    sub_active = db.is_subscribed(user.id)
    if sub_active:
        left = db.days_left(user.id)
        status_line = f"Подписка активна, осталось {left} дн."
    else:
        status_line = "Подписка не оформлена. Первый урок — бесплатно."

    text = (
        "Professor Paws — подготовка к ОГЭ, ЕГЭ и английскому\n\n"
        "3 опроса в день в бесплатном канале\n"
        "Полные уроки с теорией и практикой — в приложении\n\n"
        f"{status_line}\n\n"
        "Нажми кнопку ниже, чтобы начать."
    )

    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            [InlineKeyboardButton("Бесплатный канал", url=CHANNEL_LINK)],
        ]),
    )


async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if db.is_subscribed(user.id):
        sub = db.get_subscription(user.id) or {}
        left = db.days_left(user.id)
        plan = content.PLANS.get(sub.get("plan", ""), {}).get("label", "—")
        await update.message.reply_text(
            f"Подписка активна\n\n"
            f"Тариф: {plan}\n"
            f"Осталось: {left} дн.\n"
            f"Открывай приложение и продолжай обучение.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            ]),
        )
    else:
        await update.message.reply_text(
            "Подписка не активна.\n\n"
            "Первый урок в каждом направлении бесплатный. "
            "Полный доступ — от 45 Stars в месяц.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
                [InlineKeyboardButton("Бесплатный канал", url=CHANNEL_LINK)],
            ]),
        )


async def cmd_paysupport(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Поддержка по платежам\n\n"
        "Если оплата прошла, а доступ не появился — напиши сюда же "
        "дату и сумму платежа, разберёмся в течение 24 часов.\n\n"
        "Оплата проходит в Telegram Stars. Чек хранится в профиле Telegram."
    )


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Команды:\n"
        "/start — открыть приложение\n"
        "/status — статус подписки\n"
        "/paysupport — поддержка по оплате\n"
        "/help — эта справка"
    )


async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS:
        return
    events = db.event_counts()
    pay = db.payment_stats()
    await update.message.reply_text(
        "Статистика\n\n"
        f"Пользователей: {db.count_users()}\n"
        f"Платежей: {pay['count']} на {pay['stars']} Stars\n"
        f"Активных подписок: {len(db.customers_with_active_sub())}\n\n"
        f"События: {json.dumps(events, ensure_ascii=False)}"
    )


async def cmd_grant(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin: /grant <user_id> <days>"""
    if update.effective_user.id not in ADMIN_IDS:
        return
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("Использование: /grant <user_id> <days>")
        return
    try:
        uid = int(args[0])
        days = int(args[1])
    except ValueError:
        await update.message.reply_text("user_id и days должны быть числами")
        return
    expiry = db.activate_subscription(uid, "manual", days, is_test=True)
    await update.message.reply_text(f"Доступ выдан пользователю {uid} до {expiry:%Y-%m-%d %H:%M}")


async def cmd_refund(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Admin: /refund <telegram_payment_charge_id> — refund stars and revoke access."""
    if update.effective_user.id not in ADMIN_IDS:
        return
    if not context.args:
        await update.message.reply_text("Использование: /refund <telegram_payment_charge_id>")
        return
    charge_id = context.args[0]
    try:
        await context.bot.refund_star_payment(
            user_id=update.effective_user.id,
            telegram_payment_charge_id=charge_id,
        )
    except Exception as e:
        await update.message.reply_text(f"Возврат не удался: {e}")
        return
    # revoke access
    with db.db() as conn:
        conn.execute("DELETE FROM subscriptions WHERE user_id=?", (update.effective_user.id,))
    await update.message.reply_text("Возврат выполнен, доступ отозван.")


# ============================ PAYMENTS ============================

def plan_payload(plan_key: str, direction: str, user_id: int) -> str:
    return f"{plan_key}|{direction}|{user_id}|{int(time.time())}"


def parse_payload(payload: str) -> dict:
    parts = payload.split("|")
    if len(parts) >= 3:
        return {"plan": parts[0], "direction": parts[1], "user_id": parts[2]}
    return {"plan": "month", "direction": "oge", "user_id": "0"}


async def _make_invoice_link(application: Application, plan_key: str, direction: str, user_id: int) -> str | None:
    plan = content.PLANS[plan_key]
    payload = plan_payload(plan_key, direction, user_id)
    kwargs = dict(
        title=f"Professor Paws — {plan['label']}",
        description=f"Доступ к урокам по направлению {content.DIRECTIONS.get(direction, {}).get('name', direction)} на {plan['days']} дн.",
        payload=payload,
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label=f"Доступ на {plan['days']} дн.", amount=plan["stars"])],
    )
    if plan_key == "month":
        # Telegram subscriptions support exactly 30 days.
        try:
            return await application.bot.create_invoice_link(
                **kwargs, subscription_period=2592000
            )
        except Exception as e:
            logger.warning("subscription link failed, fallback to one-time: %s", e)
    return await application.bot.create_invoice_link(**kwargs)


async def pre_checkout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Answer immediately — Telegram cancels the payment after 10 seconds."""
    q = update.pre_checkout_query
    await q.answer(ok=True)


async def successful_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    payment = update.effective_message.successful_payment
    user = update.effective_user
    payload = parse_payload(payment.invoice_payload)
    charge_id = payment.telegram_payment_charge_id

    # Idempotency: never grant twice for the same charge.
    is_new = db.save_payment(
        charge_id, user.id, payload["plan"], payment.total_amount, payment.invoice_payload
    )
    if not is_new:
        logger.info("duplicate payment %s ignored", charge_id)
        return

    days = content.PLANS.get(payload["plan"], content.PLANS["month"])["days"]
    # If Telegram gave us a subscription expiry, honor it.
    expiry_ts = getattr(payment, "subscription_expiration_date", None)
    if expiry_ts:
        try:
            days = max(1, round((datetime.fromtimestamp(expiry_ts) - datetime.now()).total_seconds() / 86400))
        except Exception:
            pass

    db.activate_subscription(user.id, payload["plan"], days, payload["direction"])
    db.log_event(user.id, "pay", {"plan": payload["plan"], "stars": payment.total_amount})

    left = db.days_left(user.id)
    await update.effective_message.reply_text(
        "Оплата получена. Доступ активирован!\n\n"
        f"Тариф: {content.PLANS.get(payload['plan'], {}).get('label', payload['plan'])}\n"
        f"Осталось: {left} дн.\n\n"
        "Открывай приложение и продолжай обучение.",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
        ]),
    )


async def web_app_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Fallback: Mini App sent data via tg.sendData (e.g. old clients)."""
    try:
        data = json.loads(update.effective_message.web_app_data.data)
    except Exception:
        return
    if data.get("action") == "pay":
        user_id = update.effective_user.id
        plan = data.get("plan", "month")
        direction = data.get("direction", "oge")
        url = await _make_invoice_link(context.application, plan, direction, user_id)
        if url:
            await update.effective_message.reply_text(
                "Счёт готов. Нажми кнопку, чтобы оплатить.",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("Оплатить", url=url)],
                ]),
            )


# ============================ HTTP SERVER ============================

def json_response(data, status=200):
    return web.json_response(data, status=status, dumps=lambda o: json.dumps(o, ensure_ascii=False))


async def h_index(request):
    path = WEBAPP_DIR / "index.html"
    if not path.exists():
        return web.Response(text="Mini App not built", status=404)
    return web.Response(text=path.read_text(encoding="utf-8"), content_type="text/html", charset="utf-8")


async def _read_init_user(request):
    body = await request.json()
    init_data = body.get("initData") or request.headers.get("X-Init-Data", "")
    user = verify_init_data(init_data)
    if not user:
        return None, json_response({"error": "invalid_init_data"}, 401)
    return get_user_from_request(user), None


async def h_api_profile(request):
    user, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])

    sub = db.get_subscription(uid)
    subscribed = db.is_subscribed(uid)
    sub_info = None
    if subscribed and sub:
        sub_info = {
            "plan": sub["plan"],
            "days_left": db.days_left(uid),
            "expires_at": sub["expires_at"],
        }

    directions = {}
    for key, d in content.DIRECTIONS.items():
        prof = db.get_profile(uid, key)
        done = db.get_completed_lessons(uid, key)
        directions[key] = {
            "name": d["name"],
            "icon": d["icon"],
            "subject": d["subject"],
            "total": len(d["lessons"]),
            "completed": len(done),
            "completed_ids": done,
            "xp": prof["xp"],
            "streak": prof["streak"],
            "xp_next_level": (prof["xp"] // 100 + 1) * 100,
        }

    return json_response({
        "user": {
            "id": uid,
            "name": user.get("first_name", ""),
            "username": user.get("username", ""),
        },
        "subscribed": subscribed,
        "subscription": sub_info,
        "test_mode": TEST_MODE,
        "plans": {
            k: {"stars": v["stars"], "days": v["days"], "label": v["label"], "note": v["note"]}
            for k, v in content.PLANS.items()
        },
        "directions": directions,
        "channel": CHANNEL_LINK,
        "bot_username": BOT_USERNAME,
    })


async def h_api_lesson(request):
    user, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    body = await request.json()
    direction = body.get("direction", "oge")
    index = int(body.get("index", 0))

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)

    lesson = d["lessons"][index]
    free_limit = content.FREE_LESSONS
    locked = (not db.is_subscribed(uid)) and index >= free_limit

    # Do NOT send answers to the client — they are checked server-side.
    quiz_public = [
        {"q": q["q"], "options": q["options"]}
        for q in lesson["quiz"]
    ]

    # Code tasks: send prompt/starter/hint, never the expected output.
    code_public = [
        {"prompt": t.get("prompt", ""), "starter": t.get("starter", ""), "hint": t.get("hint", "")}
        for t in lesson.get("code", [])
    ]

    # A fresh attempt starts now.
    db.reset_quiz(uid, lesson["id"])

    return json_response({
        "lesson": {
            "id": lesson["id"],
            "index": index,
            "title": lesson["title"],
            "cards": lesson["cards"],
            "quiz": quiz_public,
            "code": code_public,
        },
        "lang": d.get("lang", ""),
        "locked": locked,
    })


async def h_api_answer(request):
    user, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    body = await request.json()
    direction = body.get("direction", "oge")
    index = int(body.get("index", 0))
    q_index = int(body.get("q_index", 0))
    picked = int(body.get("picked", -1))

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)
    if not db.is_subscribed(uid) and index >= content.FREE_LESSONS:
        return json_response({"error": "subscription_required"}, 402)

    lesson = d["lessons"][index]
    if not (0 <= q_index < len(lesson["quiz"])):
        return json_response({"error": "bad_question"}, 400)

    q = lesson["quiz"][q_index]
    correct = picked == q["answer"]
    db.save_answer(uid, lesson["id"], q_index, correct)

    return json_response({
        "correct": correct,
        "answer": q["answer"],
        "explain": q["explain"],
    })


async def h_api_run_code(request):
    """Check a code task: run it when possible, return output/errors."""
    user, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    body = await request.json()
    direction = body.get("direction", "python")
    index = int(body.get("index", 0))
    task_index = int(body.get("task_index", 0))
    code = str(body.get("code", ""))[:8000]

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)
    if not db.is_subscribed(uid) and index >= content.FREE_LESSONS:
        return json_response({"error": "subscription_required"}, 402)

    lesson = d["lessons"][index]
    tasks = lesson.get("code") or []
    if not (0 <= task_index < len(tasks)):
        return json_response({"error": "task_not_found"}, 404)

    task = tasks[task_index]
    lang = d.get("lang", "python")
    result = code_runner.run(lang, code, task.get("expected_output", ""), task.get("checks"))
    db.log_event(uid, "code", {"direction": direction, "index": index,
                               "task": task_index, "ok": bool(result.get("ok"))})
    return json_response(result)


async def h_api_complete(request):
    user, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    body = await request.json()
    direction = body.get("direction", "oge")
    index = int(body.get("index", 0))

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)

    if not db.is_subscribed(uid) and index >= content.FREE_LESSONS:
        return json_response({"error": "subscription_required"}, 402)

    lesson = d["lessons"][index]
    total = len(lesson["quiz"])
    # Score is computed from server-side validated answers, never trusted from the client.
    score = db.get_quiz_score(uid, lesson["id"])
    result = db.complete_lesson(uid, direction, lesson["id"], score, total)
    return json_response({"ok": True, "score": score, "total": total, **result})


async def h_api_create_invoice(request):
    user, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    body = await request.json()
    plan = body.get("plan", "month")
    direction = body.get("direction", "oge")
    if plan not in content.PLANS:
        return json_response({"error": "bad_plan"}, 400)

    db.log_event(uid, "paywall_view", {"plan": plan, "direction": direction})

    if TEST_MODE:
        # Test mode: grant access without a real payment so the whole flow can be checked.
        days = content.PLANS[plan]["days"]
        db.activate_subscription(uid, plan, days, direction, is_test=True)
        db.log_event(uid, "pay", {"plan": plan, "test": True})
        return json_response({"test": True, "ok": True, "days": days})

    try:
        url = await _make_invoice_link(request.app["tg_app"], plan, direction, uid)
    except Exception as e:
        logger.exception("create invoice failed")
        return json_response({"error": str(e)}, 500)
    if not url:
        return json_response({"error": "invoice_failed"}, 500)
    return json_response({"url": url})


async def h_admin_progress(request):
    if request.query.get("key") != ADMIN_KEY:
        return web.Response(text="forbidden", status=403)
    return web.Response(text=dashboard.render_html(), content_type="text/html", charset="utf-8")


async def h_health(request):
    return json_response({"ok": True, "time": db.now_iso()})


async def h_webhook(request):
    application: Application = request.app["tg_app"]
    try:
        data = await request.json()
    except Exception:
        return web.Response(text="bad json", status=400)
    update = Update.de_json(data, application.bot)
    await application.update_queue.put(update)
    return web.Response(text="ok")


def build_web_app(application: Application) -> web.Application:
    app = web.Application(client_max_size=1024 * 1024)
    app["tg_app"] = application

    app.router.add_get("/", h_index)
    app.router.add_get("/app", h_index)
    app.router.add_get("/health", h_health)
    app.router.add_post("/api/profile", h_api_profile)
    app.router.add_post("/api/lesson", h_api_lesson)
    app.router.add_post("/api/answer", h_api_answer)
    app.router.add_post("/api/run-code", h_api_run_code)
    app.router.add_post("/api/complete", h_api_complete)
    app.router.add_post("/api/create-invoice", h_api_create_invoice)

    app.router.add_get("/offer", legal.offer)
    app.router.add_get("/privacy", legal.privacy)
    app.router.add_get("/admin/progress", h_admin_progress)

    if WEBHOOK_URL:
        app.router.add_post(f"/webhook/{WEBHOOK_SECRET}", h_webhook)

    # static assets if any
    if (WEBAPP_DIR / "assets").exists():
        app.router.add_static("/assets/", WEBAPP_DIR / "assets")

    return app


# ============================ REMINDERS ============================

async def daily_reminder(context: ContextTypes.DEFAULT_TYPE):
    """Remind active subscribers who have not studied today."""
    today = datetime.now().date().isoformat()
    sent = 0
    for uid in db.customers_with_active_sub():
        try:
            profs = [db.get_profile(uid, d) for d in content.DIRECTIONS]
            studied_today = any(p.get("last_lesson") == today for p in profs)
            if studied_today:
                continue
            streak = max((p.get("streak") or 0) for p in profs) if profs else 0
            await context.bot.send_message(
                uid,
                "Пора заниматься! Сегодняшний урок ждёт в приложении.\n"
                + (f"Твоя серия: {streak} дн. Не теряй её." if streak else "Начни серию сегодня."),
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
                ]),
            )
            sent += 1
        except Exception as e:
            logger.debug("reminder failed for %s: %s", uid, e)
        if sent >= 200:
            break
    logger.info("daily reminder sent to %s users", sent)


async def post_init(application: Application):
    await application.bot.set_my_commands([
        BotCommand("start", "Открыть приложение"),
        BotCommand("status", "Статус подписки"),
        BotCommand("paysupport", "Поддержка по оплате"),
        BotCommand("help", "Помощь"),
    ])
    # Default menu button for ALL users (fixes stale serveo URLs cached earlier).
    try:
        await application.bot.set_chat_menu_button(
            menu_button=MenuButtonWebApp(text="Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))
        )
        logger.info("Default menu button set to %s", MINI_APP_URL)
    except Exception as e:
        logger.warning("default menu button failed: %s", e)
    # Daily reminder at 19:00 local time
    try:
        application.job_queue.run_daily(daily_reminder, time=datetime.strptime("19:00", "%H:%M").time())
    except Exception as e:
        logger.warning("job queue unavailable: %s", e)


# ============================ MAIN ============================

async def main_async():
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN is required")

    db.init_db()

    application = ApplicationBuilder().token(BOT_TOKEN).post_init(post_init).build()

    application.add_handler(CommandHandler("start", cmd_start))
    application.add_handler(CommandHandler("status", cmd_status))
    application.add_handler(CommandHandler("paysupport", cmd_paysupport))
    application.add_handler(CommandHandler("help", cmd_help))
    application.add_handler(CommandHandler(["stats", "admin_stats"], cmd_stats))
    application.add_handler(CommandHandler("grant", cmd_grant))
    application.add_handler(CommandHandler("refund", cmd_refund))
    application.add_handler(PreCheckoutQueryHandler(pre_checkout))
    application.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment))
    application.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, web_app_data))

    web_app = build_web_app(application)
    runner = web.AppRunner(web_app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", PORT)
    await site.start()
    logger.info("HTTP server on 0.0.0.0:%s", PORT)

    await application.initialize()
    await application.start()

    if WEBHOOK_URL:
        await application.bot.set_webhook(
            url=f"{WEBHOOK_URL}/webhook/{WEBHOOK_SECRET}",
            allowed_updates=["message", "callback_query", "pre_checkout_query"],
            drop_pending_updates=True,
        )
        logger.info("Webhook set to %s/webhook/%s", WEBHOOK_URL, WEBHOOK_SECRET)
    else:
        await application.updater.start_polling(allowed_updates=["message", "callback_query", "pre_checkout_query"])
        logger.info("Polling started")

    logger.info("Mini App URL: %s", MINI_APP_URL)
    logger.info("TEST_MODE=%s", TEST_MODE)

    try:
        await asyncio.Event().wait()
    finally:
        if application.updater and application.updater.running:
            await application.updater.stop()
        await application.stop()
        await application.shutdown()
        await runner.cleanup()


def main():
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
