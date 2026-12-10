"""
Professor Paws Exam Prep Bot + Mini App
========================================
Telegram bot for OGE/EGE/English exam preparation with Telegram Stars.

Mini App interface: full course, lessons, payment
Channel: free polls/questions for traffic
"""

import logging
import os
import json
import asyncio
from datetime import datetime, timedelta
from pathlib import Path

from telegram import (
    Update, InlineKeyboardButton, InlineKeyboardMarkup,
    LabeledPrice, BotCommand, WebAppInfo, MenuButtonWebApp
)
from telegram.constants import ParseMode
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, PreCheckoutQueryHandler,
    ContextTypes
)

import aiohttp
from aiohttp import web

# ===================== CONFIG =====================

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
PORT = int(os.environ.get("PORT", 8080))
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "")
SECRET = os.environ.get("WEBHOOK_SECRET", "profpaws2026")
CHANNEL_LINK = os.environ.get("CHANNEL_LINK", "https://t.me/professorkitten")
MINI_APP_URL = os.environ.get("MINI_APP_URL", f"http://localhost:{PORT}")

SUBSCRIPTION_PRICE_STARS = 45
SUBSCRIPTION_DAYS = 30
SUBSCRIPTION_PERIOD = 2592000

TEST_MODE = os.environ.get("TEST_MODE", "").lower() in ("true", "1", "yes", "y")
TEST_DAYS = 1

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
USERS_FILE = DATA_DIR / "users.json"
MINI_APP_DIR = Path("mini-app")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ===================== DATA LAYER =====================

def load_users() -> dict:
    if USERS_FILE.exists():
        try:
            return json.loads(USERS_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, IOError):
            return {}
    return {}

def save_users(users: dict):
    USERS_FILE.write_text(json.dumps(users, ensure_ascii=False, indent=2), encoding="utf-8")

def get_user_subscription(user_id: int) -> dict | None:
    users = load_users()
    return users.get(str(user_id))

def set_user_subscription(user_id: int, sub_data: dict):
    users = load_users()
    users[str(user_id)] = sub_data
    save_users(users)

def is_subscription_active(user_id: int) -> bool:
    sub = get_user_subscription(user_id)
    if not sub or not sub.get("active", False):
        return False
    try:
        expiry = datetime.fromisoformat(sub["expires_at"])
        return datetime.now() < expiry
    except (ValueError, KeyError):
        return False

def days_until_expiry(user_id: int) -> int:
    sub = get_user_subscription(user_id)
    if not sub:
        return 0
    try:
        expiry = datetime.fromisoformat(sub["expires_at"])
        return max(0, (expiry - datetime.now()).days)
    except (ValueError, KeyError):
        return 0

# ===================== BOT HANDLERS =====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start — open Mini App."""
    user = update.effective_user
    logger.info(f"User {user.id} @{user.username} started the bot")

    # Set menu button to open Mini App
    await context.bot.set_chat_menu_button(
        chat_id=user.id,
        menu_button=MenuButtonWebApp(text="🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))
    )

    text = (
        "🐱 *Professor Paws* — подготовка к ОГЭ, ЕГЭ и английскому\n\n"
        "📢 *Бесплатный канал* — опросы и вопросы каждый день\n"
        "🎓 *Курс* — полная подготовка по подписке (45 Stars/мес)\n\n"
        "👇 Нажми кнопку ниже, чтобы открыть курс"
    )

    await update.message.reply_text(
        text,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            [InlineKeyboardButton("📢 Бесплатный канал", url=CHANNEL_LINK)],
        ]),
        parse_mode=ParseMode.MARKDOWN
    )

async def web_app_data_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle data sent from Mini App (payment request)."""
    user = update.effective_user
    data = json.loads(update.effective_message.web_app_data.data)
    logger.info(f"WebApp data from {user.id}: {data}")

    action = data.get("action")
    if action == "pay":
        direction = data.get("direction", "oge")
        direction_ru = {"oge": "ОГЭ", "ege": "ЕГЭ", "eng": "Английский"}.get(direction, "ОГЭ")

        if TEST_MODE:
            # Test mode: grant free access directly
            now = datetime.now()
            expiry = now + timedelta(days=TEST_DAYS)
            sub_data = {
                "user_id": user.id, "username": user.username or "",
                "full_name": user.full_name or "", "direction": direction_ru,
                "active": True, "started_at": now.isoformat(), "expires_at": expiry.isoformat(),
                "telegram_payment_charge_id": "test", "provider_payment_charge_id": "test",
                "total_amount": 0, "currency": "TEST", "is_test": True, "renewals": 0,
            }
            set_user_subscription(user.id, sub_data)
            await update.effective_message.reply_text(
                "🎉 *Тестовый доступ активирован!*\n\n"
                "Открой курс и начни обучение 👇",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
                ]),
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            # Send Stars invoice
            payload = f"sub_{direction}_{user.id}_{int(datetime.now().timestamp())}"
            await context.bot.send_invoice(
                chat_id=user.id,
                title=f"Professor Paws — {direction_ru}",
                description=f"Месячная подписка на курс по {direction_ru}",
                payload=payload,
                provider_token="",
                currency="XTR",
                prices=[LabeledPrice(label="Месячная подписка (30 дней)", amount=SUBSCRIPTION_PRICE_STARS)],
                need_name=False, need_phone_number=False, need_email=False,
                need_shipping_address=False, is_flexible=False,
                max_tip_amount=0, suggested_tip_amounts=[],
            )

async def pre_checkout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.pre_checkout_query
    logger.info(f"Pre-checkout: user {query.from_user.id}, payload={query.invoice_payload}")
    await query.answer(ok=True)

async def successful_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    payment = update.effective_message.successful_payment
    user = update.effective_user
    payload = payment.invoice_payload

    direction = "ОГЭ"
    if "oge" in payload: direction = "ОГЭ"
    elif "ege" in payload: direction = "ЕГЭ"
    elif "eng" in payload: direction = "Английский"

    now = datetime.now()
    expiry = now + timedelta(days=SUBSCRIPTION_DAYS)
    existing = get_user_subscription(user.id)
    renewals = (existing.get("renewals", 0) if existing else 0) + 1 if existing and existing.get("active") else 0

    sub_data = {
        "user_id": user.id, "username": user.username or "",
        "full_name": user.full_name or "", "direction": direction,
        "active": True, "started_at": now.isoformat(), "expires_at": expiry.isoformat(),
        "telegram_payment_charge_id": payment.telegram_payment_charge_id,
        "provider_payment_charge_id": payment.provider_payment_charge_id,
        "total_amount": payment.total_amount, "currency": payment.currency,
        "renewals": renewals,
    }
    set_user_subscription(user.id, sub_data)
    logger.info(f"Subscription activated for user {user.id} until {expiry.isoformat()}")

    await update.effective_message.reply_text(
        "🎉 *Доступ Активирован!*\n\nОткрывай курс и начинай подготовку! Удачи на экзаменах! 🐱",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            [InlineKeyboardButton("📢 Канал с опросами", url=CHANNEL_LINK)],
        ]),
        parse_mode=ParseMode.MARKDOWN
    )

async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if is_subscription_active(user.id):
        sub = get_user_subscription(user.id)
        days = days_until_expiry(user.id)
        await update.message.reply_text(
            f"✅ *Подписка активна*\n\n"
            f"📌 Курс: *{sub.get('direction', 'ОГЭ')}*\n"
            f"⏳ Осталось: *{days} дн.*\n\n"
            f"Открывай курс и продолжай подготовку!",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
            ]),
            parse_mode=ParseMode.MARKDOWN
        )
    else:
        await update.message.reply_text(
            "❌ *Подписка не активна*\n\n"
            "Оформи подписку, чтобы получить доступ к полному курсу.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🚀 Открыть курс", web_app=WebAppInfo(url=MINI_APP_URL))],
                [InlineKeyboardButton("📢 Бесплатный канал", url=CHANNEL_LINK)],
            ]),
            parse_mode=ParseMode.MARKDOWN
        )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 *Помощь*\n\n"
        "/start — Открыть курс\n"
        "/status — Статус подписки\n"
        "/help — Эта справка",
        parse_mode=ParseMode.MARKDOWN
    )

async def post_init(application: Application):
    await application.bot.set_my_commands([
        BotCommand("start", "🏠 Открыть курс"),
        BotCommand("status", "✅ Статус подписки"),
        BotCommand("help", "❓ Помощь"),
    ])
    logger.info("Bot commands set")

# ===================== HTTP SERVER (Mini App + API) =====================

async def handle_mini_app(request):
    """Serve the Mini App index.html."""
    html_path = MINI_APP_DIR / "index.html"
    if html_path.exists():
        return web.Response(
            text=html_path.read_text(encoding="utf-8"),
            content_type="text/html; charset=utf-8"
        )
    return web.Response(text="Mini App not found", status=404)

async def handle_check_subscription(request):
    """API endpoint: check subscription status for a user."""
    try:
        body = await request.json()
        init_data = body.get("initData", "")

        # Parse user_id from initData (simplified — in production verify with bot token)
        user_id = None
        if init_data:
            # initData is URL-encoded; extract user field
            import urllib.parse
            params = urllib.parse.parse_qs(init_data)
            user_str = params.get("user", [None])[0]
            if user_str:
                try:
                    user_data = json.loads(urllib.parse.unquote(user_str))
                    user_id = user_data.get("id")
                except (json.JSONDecodeError, AttributeError):
                    pass

        if not user_id:
            return web.json_response({"error": "no_user"}, status=400)

        user_id = int(user_id)
        is_subscriber = is_subscription_active(user_id)
        sub = get_user_subscription(user_id)

        return web.json_response({
            "user_id": user_id,
            "is_subscriber": is_subscriber,
            "subscription": {
                "direction": sub.get("direction", "") if sub else "",
                "expires_at": sub.get("expires_at", "") if sub else "",
                "days_left": days_until_expiry(user_id) if sub else 0,
            } if is_subscriber and sub else None,
        })

    except Exception as e:
        logger.error(f"Check subscription error: {e}")
        return web.json_response({"error": str(e)}, status=500)

async def handle_test_grant(request):
    """Test endpoint: grant 1-day free access."""
    body = await request.json()
    user_id = body.get("user_id")
    direction = body.get("direction", "ОГЭ")
    if not user_id:
        return web.json_response({"error": "no_user_id"}, status=400)

    now = datetime.now()
    expiry = now + timedelta(days=TEST_DAYS)
    sub_data = {
        "user_id": user_id, "username": "", "full_name": "",
        "direction": direction, "active": True,
        "started_at": now.isoformat(), "expires_at": expiry.isoformat(),
        "telegram_payment_charge_id": "test", "provider_payment_charge_id": "test",
        "total_amount": 0, "currency": "TEST", "is_test": True, "renewals": 0,
    }
    set_user_subscription(user_id, sub_data)
    return web.json_response({"ok": True, "expires_at": expiry.isoformat()})

async def init_http_server(bot_app):
    """Initialize and return aiohttp server."""
    app = web.Application()

    # Mini App frontend
    app.router.add_get("/", handle_mini_app)
    app.router.add_get("/mini-app", handle_mini_app)

    # API endpoints
    app.router.add_post("/api/check-subscription", handle_check_subscription)
    app.router.add_post("/api/test-grant", handle_test_grant)

    return app

# ===================== MAIN =====================

async def run_bot_with_http():
    """Run both the Telegram bot and HTTP server."""
    if not BOT_TOKEN:
        logger.error("BOT_TOKEN is not set!")
        return

    # Build bot
    builder = Application.builder().token(BOT_TOKEN)
    builder.post_init(post_init)
    bot = builder.build()

    bot.add_handler(CommandHandler("start", start))
    bot.add_handler(CommandHandler("status", status_cmd))
    bot.add_handler(CommandHandler("help", help_cmd))
    bot.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, web_app_data_handler))
    bot.add_handler(PreCheckoutQueryHandler(pre_checkout))
    bot.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment))

    # Start bot
    if WEBHOOK_URL:
        # Webhook mode
        webhook_path = f"/webhook/{SECRET}"
        full_webhook = f"{WEBHOOK_URL}{webhook_path}"
        await bot.bot.set_webhook(url=full_webhook, allowed_updates=["message", "callback_query", "pre_checkout_query"])
        logger.info(f"Webhook set to {full_webhook}")

        # Start webhook server
        app = await init_http_server(bot)

        # Add webhook endpoint to the same server
        async def webhook_handler(request):
            data = await request.json()
            update = Update.de_json(data, bot.bot)
            if update:
                await bot.process_update(update)
            return web.Response(text="ok")

        app.router.add_post(webhook_path, webhook_handler)
        app_runner = web.AppRunner(app)
        await app_runner.setup()
        site = web.TCPSite(app_runner, "0.0.0.0", PORT)
        await site.start()
        logger.info(f"HTTP+Webhook server running on 0.0.0.0:{PORT}")

        # Keep running
        await asyncio.Event().wait()

    else:
        # Polling mode + HTTP server
        app = await init_http_server(bot)
        runner = web.AppRunner(app)
        await runner.setup()
        site = web.TCPSite(runner, "0.0.0.0", PORT)
        await site.start()
        logger.info(f"HTTP server running on 0.0.0.0:{PORT}")

        # Start bot polling
        await bot.initialize()
        await bot.start()
        logger.info("Bot started in polling mode")

        # Run both
        try:
            await asyncio.gather(
                bot.updater.start_polling(allowed_updates=["message", "callback_query", "pre_checkout_query"]),
                asyncio.Event().wait()
            )
        finally:
            await bot.stop()
            await runner.cleanup()

def main():
    if TEST_MODE:
        logger.info("=" * 50)
        logger.info("🔴 TEST MODE — free 1-day access enabled")
        logger.info("=" * 50)
    else:
        logger.info("💰 PRODUCTION MODE — Telegram Stars payments active")
    logger.info(f"Mini App URL: {MINI_APP_URL}")
    logger.info(f"Channel: {CHANNEL_LINK}")

    asyncio.run(run_bot_with_http())

if __name__ == "__main__":
    main()