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

def verify_init_data(init_data: str) -> tuple[dict, str | None] | tuple[None, None]:
    """Validate Telegram WebApp initData signature. Returns (user_dict, start_param) or (None, None)."""
    if not init_data:
        return None, None
    try:
        parsed = dict(urllib.parse.parse_qsl(init_data, keep_blank_values=True))
    except Exception:
        return None, None
    received_hash = parsed.pop("hash", None)
    if not received_hash:
        return None, None
    data_check_string = "\n".join(f"{k}={v}" for k, v in sorted(parsed.items()))
    secret_key = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
    computed = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(computed, received_hash):
        return None, None
    # auth_date freshness: 24h
    try:
        auth_date = int(parsed.get("auth_date", "0"))
    except ValueError:
        return None, None
    if time.time() - auth_date > 86400:
        return None, None
    try:
        user = json.loads(parsed.get("user", "{}"))
    except json.JSONDecodeError:
        return None, None
    if not user.get("id"):
        return None, None
    start_param = (parsed.get("start_param") or "")[:64] or None
    return user, start_param


def get_user_from_request(user_json: dict, source: str | None = None) -> dict:
    uid = int(user_json["id"])
    db.upsert_user(uid, user_json.get("username", ""), user_json.get("first_name", ""), source)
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
        status_line = f"✅ Подписка активна (осталось <b>{left} дн.</b>)"
    else:
        status_line = "🎁 <b>1 первый урок</b> — бесплатно, дальше подписка"

    text = (
        "<b>Professor Paws</b> — 120 микро-уроков по 5 минут в день 🐱\n\n"
        "📐 <b>Экзамены и язык:</b> ОГЭ, ЕГЭ (профиль), Английский\n"
        "💻 <b>Код с нуля:</b> Python, Rust, C++ с автопроверкой\n\n"
        "• Короткие карточки теории без воды\n"
        "• Практика с разбором каждой ошибки\n"
        "• XP и серия дней\n\n"
        f"{status_line}\n\n"
        "Открой мини-приложение кнопкой ниже 👇"
    )

    await update.message.reply_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            [InlineKeyboardButton("📢 Бесплатный канал", url=CHANNEL_LINK)],
        ]),
    )


async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if db.is_subscribed(user.id):
        sub = db.get_subscription(user.id) or {}
        left = db.days_left(user.id)
        plan = content.PLANS.get(sub.get("plan", ""), {}).get("label", "—")
        await update.message.reply_text(
            f"✅ <b>Подписка активна</b>\n\n"
            f"Тариф: <b>{plan}</b>\n"
            f"Осталось: <b>{left} дн.</b>\n\n"
            f"Открывай приложение и продолжай серию.",
            parse_mode=ParseMode.HTML,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            ]),
        )
    else:
        await update.message.reply_text(
            "<b>Подписка не активна</b>\n\n"
            "Первый урок — бесплатный тест формата.\n"
            "Полный доступ ко всем 120 урокам — <b>149 Stars</b>/мес (или 49 Stars на неделю).",
            parse_mode=ParseMode.HTML,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
                [InlineKeyboardButton("📢 Бесплатный канал", url=CHANNEL_LINK)],
            ]),
        )


async def cmd_paysupport(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "<b>Поддержка по платежам</b>\n\n"
        "Если оплата в Telegram Stars прошла, а доступ не появился — напиши сюда "
        "дату и сумму платежа, разберёмся в течение 24 часов.\n\n"
        "Чек всегда хранится в профиле Telegram.",
        parse_mode=ParseMode.HTML,
    )


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "<b>Команды Professor Paws</b>\n\n"
        "/start — открыть приложение\n"
        "/status — статус подписки\n"
        "/paysupport — поддержка по оплате\n"
        "/help — эта справка",
        parse_mode=ParseMode.HTML,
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
    """Admin: /refund <telegram_payment_charge_id> [user_id] — refund stars and revoke access."""
    if update.effective_user.id not in ADMIN_IDS:
        return
    if not context.args:
        await update.message.reply_text("Использование: /refund <telegram_payment_charge_id> [user_id]")
        return
    charge_id = context.args[0]
    pay_row = db.get_payment(charge_id)
    if pay_row:
        target_uid = pay_row["user_id"]
    elif len(context.args) >= 2:
        try:
            target_uid = int(context.args[1])
        except ValueError:
            await update.message.reply_text("user_id должен быть числом")
            return
    else:
        await update.message.reply_text("Платёж не найден в базе. Укажите user_id: /refund <charge_id> <user_id>")
        return

    try:
        await context.bot.refund_star_payment(
            user_id=target_uid,
            telegram_payment_charge_id=charge_id,
        )
    except Exception as e:
        await update.message.reply_text(f"Возврат не удался: {e}")
        return
    with db.db() as conn:
        conn.execute("DELETE FROM subscriptions WHERE user_id=?", (target_uid,))
    await update.message.reply_text(f"Возврат выполнен для {target_uid}, доступ отозван.")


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

    referrer_id = db.reward_referrer_on_payment(user.id, bonus_days=7)
    if referrer_id:
        try:
            await context.bot.send_message(
                referrer_id,
                "🎉 Твой друг оплатил подписку Professor Paws!\n"
                "Тебе начислено <b>+7 дней PRO</b>. Спасибо за рекомендацию!",
                parse_mode=ParseMode.HTML,
            )
        except Exception as e:
            logger.debug("ref notify failed for %s: %s", referrer_id, e)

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


async def h_content_local(request):
    path = WEBAPP_DIR / "content.local.js"
    if not path.exists():
        return web.Response(text="", status=404)
    return web.Response(
        text=path.read_text(encoding="utf-8"),
        content_type="application/javascript",
        charset="utf-8",
    )


async def _read_init_user(request):
    body = await request.json()
    init_data = body.get("initData") or request.headers.get("X-Init-Data", "")
    user, start_param = verify_init_data(init_data)
    if not user:
        return None, None, json_response({"error": "invalid_init_data"}, 401)
    source = start_param or (str(body.get("startapp") or "")[:64] or None)
    return get_user_from_request(user, source), body, None


def is_lesson_locked(uid: int, direction: str, index: int, lesson_id: str) -> bool:
    """Only 1 free lesson total across the whole account before paywall."""
    if db.is_subscribed(uid):
        return False
    if index >= content.FREE_LESSONS:
        return True
    if db.has_completed_lesson(uid, direction, lesson_id):
        return False
    return db.count_all_completed_lessons(uid) >= content.FREE_LESSONS


async def h_api_profile(request):
    user, _, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])

    sub = db.get_subscription(uid)
    subscribed = db.is_subscribed(uid)
    total_completed = db.count_all_completed_lessons(uid)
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
            "lang": d.get("lang", ""),
            "total": len(d["lessons"]),
            "completed": len(done),
            "completed_ids": done,
            "xp": prof["xp"],
            "streak": prof["streak"],
            "xp_next_level": (prof["xp"] // 100 + 1) * 100,
            "lessons": [
                {
                    "id": l["id"],
                    "title": l["title"],
                    "has_code": bool(l.get("code")),
                }
                for l in d["lessons"]
            ],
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
        "free_lessons": content.FREE_LESSONS,
        "free_trial_used": (not subscribed) and (total_completed >= content.FREE_LESSONS),
        "plans": {
            k: {"stars": v["stars"], "days": v["days"], "label": v["label"], "note": v["note"]}
            for k, v in content.PLANS.items()
        },
        "directions": directions,
        "referral": {
            "link": f"https://t.me/{BOT_USERNAME}?start=ref_{uid}",
            **db.get_referral_stats(uid),
        },
        "channel": CHANNEL_LINK,
        "bot_username": BOT_USERNAME,
    })


async def h_api_lesson(request):
    user, body, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    direction = body.get("direction", "oge")
    index = int(body.get("index", 0))

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)

    lesson = d["lessons"][index]
    locked = is_lesson_locked(uid, direction, index, lesson["id"])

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
    user, body, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    direction = body.get("direction", "oge")
    index = int(body.get("index", 0))
    q_index = int(body.get("q_index", 0))
    picked = int(body.get("picked", -1))

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)
    lesson = d["lessons"][index]
    if is_lesson_locked(uid, direction, index, lesson["id"]):
        return json_response({"error": "subscription_required"}, 402)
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
    user, body, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    direction = body.get("direction", "python")
    index = int(body.get("index", 0))
    task_index = int(body.get("task_index", 0))
    code = str(body.get("code", ""))[:8000]

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)
    lesson = d["lessons"][index]
    if is_lesson_locked(uid, direction, index, lesson["id"]):
        return json_response({"error": "subscription_required"}, 402)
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
    user, body, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    direction = body.get("direction", "oge")
    index = int(body.get("index", 0))

    d = content.DIRECTIONS.get(direction)
    if not d or not (0 <= index < len(d["lessons"])):
        return json_response({"error": "lesson_not_found"}, 404)

    lesson = d["lessons"][index]
    if is_lesson_locked(uid, direction, index, lesson["id"]):
        return json_response({"error": "subscription_required"}, 402)

    total = len(lesson["quiz"])
    # Score is computed from server-side validated answers, never trusted from the client.
    score = db.get_quiz_score(uid, lesson["id"])
    result = db.complete_lesson(uid, direction, lesson["id"], score, total)
    return json_response({"ok": True, "score": score, "total": total, **result})


async def h_api_event(request):
    """Log safe client-side funnel events (onboarding_done, paywall_view, checkout_click)."""
    user, body, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    event = str(body.get("event", ""))
    if event not in ("onboarding_done", "paywall_view", "checkout_click"):
        return json_response({"error": "bad_event"}, 400)
    meta = body.get("meta")
    if not isinstance(meta, dict):
        meta = {}
    db.log_event(uid, event, meta)
    return json_response({"ok": True})


async def h_api_create_invoice(request):
    user, body, err = await _read_init_user(request)
    if err:
        return err
    uid = int(user["id"])
    plan = body.get("plan", "month")
    direction = body.get("direction", "oge")
    if plan not in content.PLANS:
        return json_response({"error": "bad_plan"}, 400)

    db.log_event(uid, "checkout_click", {"plan": plan, "direction": direction})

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
    app.router.add_get("/content.local.js", h_content_local)
    app.router.add_get("/health", h_health)
    app.router.add_post("/api/profile", h_api_profile)
    app.router.add_post("/api/lesson", h_api_lesson)
    app.router.add_post("/api/answer", h_api_answer)
    app.router.add_post("/api/run-code", h_api_run_code)
    app.router.add_post("/api/complete", h_api_complete)
    app.router.add_post("/api/event", h_api_event)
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

    # One-time gentle follow-up for users who finished their free trial lesson and didn't subscribe
    nudged = 0
    for uid in db.non_payers_to_nudge():
        try:
            await context.bot.send_message(
                uid,
                "Твой 1-й урок уже пройден 🔥\n\n"
                "Следующие 119 уроков по ОГЭ, ЕГЭ, английскому и коду ждут внутри.\n"
                "Открой полный доступ — от 49 Stars за неделю или 149 Stars на месяц.",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🔓 Открыть все 120 уроков", web_app=WebAppInfo(url=MINI_APP_URL))],
                ]),
            )
            db.log_event(uid, "nudge_sent", {})
            nudged += 1
        except Exception as e:
            logger.debug("nudge failed for %s: %s", uid, e)
        if nudged >= 100:
            break
    if nudged:
        logger.info("non-payer nudge sent to %s users", nudged)


def _channel_chat_id() -> str:
    link = CHANNEL_LINK.rstrip("/")
    slug = link.rsplit("/", 1)[-1].lstrip("@")
    return f"@{slug}" if slug else "@professorkitten"


def _pick_next_channel_quiz():
    """Round-robin across directions to pick an unposted quiz."""
    dirs = ["oge", "ege", "eng", "python", "rust", "cpp"]
    max_len = max(len(content.DIRECTIONS[d]["lessons"]) for d in dirs if d in content.DIRECTIONS)
    for l_idx in range(max_len):
        for d_key in dirs:
            d = content.DIRECTIONS.get(d_key)
            if not d or l_idx >= len(d["lessons"]):
                continue
            lesson = d["lessons"][l_idx]
            for q_idx, q in enumerate(lesson.get("quiz", [])):
                key = f"{lesson['id']}:q{q_idx}"
                if not db.was_channel_posted(key):
                    return key, d_key, d["name"], lesson, q
    return None


async def publish_next_channel_quiz(bot) -> str | None:
    picked = _pick_next_channel_quiz()
    if not picked:
        return None
    post_key, d_key, d_name, lesson, q = picked
    chat_id = _channel_chat_id()
    opts = [o[:100] for o in q["options"][:10]]
    question = f"{d_name} · {lesson['title']}\n\n{q['q']}"[:255]
    explain = (q.get("explain") or "")[:200]
    await bot.send_poll(
        chat_id=chat_id,
        question=question,
        options=opts,
        type="quiz",
        correct_option_id=q["answer"],
        explanation=explain,
        is_anonymous=True,
    )
    db.mark_channel_posted(post_key, d_key, lesson["id"])
    # Follow-up CTA with source link every few polls
    await bot.send_message(
        chat_id=chat_id,
        text=f"Разбор и ещё 120 уроков (ОГЭ, ЕГЭ, English, Python, Rust, C++) — в мини-приложении.\nПервый урок бесплатно 👇",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🚀 Пройти 1-й урок бесплатно", url=f"https://t.me/{BOT_USERNAME}?start=channel")],
        ]),
    )
    return post_key


async def daily_channel_post(context: ContextTypes.DEFAULT_TYPE):
    try:
        key = await publish_next_channel_quiz(context.bot)
        if key:
            logger.info("posted channel quiz %s", key)
    except Exception as e:
        logger.warning("channel autopost failed: %s", e)


async def cmd_post_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS:
        return
    try:
        key = await publish_next_channel_quiz(context.bot)
        await update.message.reply_text(f"Опубликовано в канал: {key}" if key else "Новые вопросы закончились.")
    except Exception as e:
        await update.message.reply_text(f"Ошибка публикации: {e}")


async def post_init(application: Application):
    await application.bot.set_my_commands([
        BotCommand("start", "Открыть приложение"),
        BotCommand("status", "Статус подписки"),
        BotCommand("paysupport", "Поддержка по оплате"),
        BotCommand("help", "Помощь"),
    ])
    try:
        await application.bot.set_my_short_description(
            short_description="120 микро-уроков по 5 мин: ОГЭ, ЕГЭ, English, Python, Rust, C++. 1-й урок бесплатно!"
        )
        await application.bot.set_my_description(
            description=(
                "Professor Paws — подготовка к ОГЭ, ЕГЭ, английскому и программированию с нуля (Python, Rust, C++) "
                "прямо внутри Telegram.\n\n"
                "• Короткие уроки по 5 минут: теория + тест + проверка кода\n"
                "• Разбор каждой ошибки\n"
                "• Первый урок — бесплатно"
            )
        )
    except Exception as e:
        logger.warning("set_my_description failed: %s", e)
    # Default menu button for ALL users (fixes stale serveo URLs cached earlier).
    try:
        await application.bot.set_chat_menu_button(
            menu_button=MenuButtonWebApp(text="Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))
        )
        logger.info("Default menu button set to %s", MINI_APP_URL)
    except Exception as e:
        logger.warning("default menu button failed: %s", e)
    # Daily reminder at 19:00 local time + automated channel quizzes at 12:00 and 18:00
    try:
        application.job_queue.run_daily(daily_reminder, time=datetime.strptime("19:00", "%H:%M").time())
        application.job_queue.run_daily(daily_channel_post, time=datetime.strptime("12:00", "%H:%M").time())
        application.job_queue.run_daily(daily_channel_post, time=datetime.strptime("18:00", "%H:%M").time())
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
    application.add_handler(CommandHandler("post_now", cmd_post_now))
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
