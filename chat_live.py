"""Run Professor Paws in private Telegram chats without a public web host."""
import os
from pathlib import Path
from telegram import InlineKeyboardButton as Button, InlineKeyboardMarkup as Keys, MenuButtonCommands
from telegram.ext import CommandHandler, CallbackQueryHandler, MessageHandler, filters, ApplicationBuilder
import bot as b
import content
import db
import campaigns
from telegram.error import TelegramError


def key(text, action):
    return [Button(text, callback_data=action)]


def menu():
    return Keys([key(d["name"], f"list:{k}:0") for k,d in content.DIRECTIONS.items()]
                + [key("Тарифы ⭐", "plans:oge:0")])


async def start(update, ctx):
    u = update.effective_user
    code = ctx.args[0][:64] if ctx.args else None
    if code in campaigns.ADS:
        with db.db() as c:
            fresh = not c.execute("SELECT 1 FROM users WHERE user_id=?", (u.id,)).fetchone()
        campaigns.record(u.id,code,fresh)
    db.upsert_user(u.id, u.username or "", u.first_name or "", code)
    if code in campaigns.ADS:
        k = campaigns.ADS[code]
        lesson = content.DIRECTIONS[k]["lessons"][0]
        if not b.is_lesson_locked(u.id,k,0,lesson["id"]):
            return await update.message.reply_text(
                f"🐾 {lesson['title']}\n\nКороткая теория и тест с разбором ответов. Открыть урок можно бесплатно.",
                reply_markup=Keys([key("Начать урок", f"read:{k}:0"),key("Другие курсы","home")]))
    try:
        await ctx.bot.set_chat_menu_button(chat_id=u.id, menu_button=MenuButtonCommands())
    except TelegramError:
        pass
    await update.message.reply_text("🐾 Professor Paws\n\n120 уроков с теорией и тестами прямо в чате. "
        + (f"Осталось {db.days_left(u.id)} дн. доступа." if db.is_subscribed(u.id)
           else "Первый урок одного направления бесплатно.") + "\n\nВыберите курс", reply_markup=menu())


async def ads(update, ctx):
    if update.effective_user.id in b.ADMIN_IDS:
        await update.message.reply_text(campaigns.report(b.ADMIN_IDS))


async def status(update, ctx):
    days = db.days_left(update.effective_user.id)
    await update.message.reply_text(f"Доступ на {days} дн." if days else "Активного доступа пока нет.", reply_markup=menu())


async def support(update, ctx):
    uid = update.effective_user.id
    db.log_event(uid, "payment_support")
    await update.message.reply_text("Обращение зарегистрировано. Проверьте /status. "
        "Список заявок доступен администратору бота. Не присылайте данные карты.")


async def tickets(update, ctx):
    if update.effective_user.id in b.ADMIN_IDS:
        with db.db() as c:
            rows = c.execute("SELECT user_id,created_at FROM events WHERE event='payment_support' ORDER BY id DESC LIMIT 20").fetchall()
        await update.message.reply_text("\n".join(f"{r[0]} · {r[1]}" for r in rows) or "Заявок нет")


async def click(update, ctx):
    q = update.callback_query
    await q.answer()
    if q.message.chat.type != "private":
        return
    uid = q.from_user.id
    async def show(text, rows):
        await q.edit_message_text(text, reply_markup=Keys(rows))
    if q.data == "home":
        return await q.edit_message_text("Выберите направление", reply_markup=menu())
    action, k, number, *args = q.data.split(":")
    d = content.DIRECTIONS[k]
    lessons = d["lessons"]
    i = int(number)
    home = key("‹ Курсы", "home")
    if action == "list":
        done = db.get_completed_lessons(uid, k)
        rows = [key(("✓ " if item["id"] in done else "") + f"{n+1}. {item['title']}"[:55], f"read:{k}:{n}")
                for n,item in enumerate(lessons[i:i+6], i)]
        if i: rows.append(key("← Назад", f"list:{k}:{i-6}"))
        if i+6 < len(lessons): rows.append(key("Ещё уроки →", f"list:{k}:{i+6}"))
        return await show(f"{d['name']} · Пройдено {len(done)} из {len(lessons)}", rows+[home])
    lesson = lessons[i]
    lid = lesson["id"]
    back = key("‹ К урокам", f"list:{k}:{i//6*6}")
    if action == "buy" and not db.is_subscribed(uid):
        plan = args[0]
        db.log_event(uid,"checkout_click", {"plan":plan})
        url = await b._make_invoice_link(ctx.application,plan,k,uid)
        return await show("Все курсы · " + ("Автопродление каждые 30 дней до отмены в Telegram." if plan=="month" else "Разовый платёж.")
            + " Поддержка /paysupport", [[Button(f"Оплатить {content.PLANS[plan]['stars']} ⭐",url=url)],back,home])
    if action in ("plans","buy") or b.is_lesson_locked(uid,k,i,lid):
        if db.is_subscribed(uid):
            return await show(f"Доступ уже активен на {db.days_left(uid)} дн.",[back,home])
        db.log_event(uid,"paywall_view")
        return await show("Все 120 уроков · 6 направлений\n\n30 дней с автопродлением до отмены. "
            "7 и 90 дней оплачиваются один раз. Поддержка /paysupport",
            [key(f"{p['days']} дн. · {p['stars']} ⭐",f"buy:{k}:{i}:{plan}") for plan,p in content.PLANS.items()]+[back,home])
    if action=="read":
        db.reset_quiz(uid,lid)
        body = "\n\n".join(c["title"]+"\n"+c["text"] for c in lesson["cards"])
        return await show(lesson["title"]+"\n\n"+body,[key("Начать тест",f"quiz:{k}:{i}:0"),back])
    j = int(args[0])
    quiz = lesson["quiz"]
    item = quiz[j]
    if action=="quiz":
        options = "\n".join(f"{n+1}. {v}" for n,v in enumerate(item["options"]))
        return await show(f"{j+1}/{len(quiz)} · {item['q']}\n\n{options}",
            [[Button(str(n+1),callback_data=f"pick:{k}:{i}:{j}:{n}") for n in range(len(item["options"]))],back])
    ok = int(args[1]) == item["answer"]
    db.save_answer(uid,lid,j,ok)
    text = ("✓ Верно" if ok else "Правильный ответ — "+str(item["options"][item["answer"]]))+"\n\n"+item["explain"]
    if j+1<len(quiz):
        return await show(text,[key("Дальше →",f"quiz:{k}:{i}:{j+1}"),back])
    score = db.get_quiz_score(uid,lid)
    db.complete_lesson(uid,k,lid,score,len(quiz))
    rows = [key("Следующий урок →",f"read:{k}:{i+1}")] if i+1<len(lessons) else []
    await show(text+f"\n\nУрок завершён · {score} из {len(quiz)}",rows+[back,home])


async def setup(app):
    if (await app.bot.get_webhook_info()).url:
        raise RuntimeError("Webhook active, local polling cancelled")
    await b.restore_purchases(app.bot)
    await app.bot.set_chat_menu_button(menu_button=MenuButtonCommands())
    await app.bot.set_my_commands([("start","Курсы"),("status","Мой доступ"),("paysupport","Помощь с оплатой")])
    print("READY",flush=True)


def main():
    if b.TEST_MODE or not b.BOT_TOKEN or b.WEBHOOK_URL:
        raise RuntimeError("Requires production polling configuration")
    db.DB_PATH = Path("data") / "chat-live.db"
    db.init_db()
    app = ApplicationBuilder().token(b.BOT_TOKEN).post_init(setup).build()
    for name,handler in dict(start=start,ads=ads,help=start,status=status,paysupport=support,tickets=tickets,
                             stats=b.cmd_stats,refund=b.cmd_refund,funnel=b.cmd_funnel).items():
        app.add_handler(CommandHandler(name,handler,filters=filters.ChatType.PRIVATE))
    app.add_handler(CallbackQueryHandler(click,pattern=r"^(home$|(?:list|plans|read|buy|quiz|pick):)"))
    app.add_handler(b.PreCheckoutQueryHandler(b.pre_checkout))
    app.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT,b.successful_payment))
    app.run_polling(drop_pending_updates=False,allowed_updates=["message","callback_query","pre_checkout_query"])


if __name__=="__main__":
    os.chdir(Path(__file__).parent)
    for line in Path(".env").read_text(encoding="utf-8-sig").splitlines():
        if line.partition("=")[0] in ("BOT_TOKEN","ADMIN_IDS","BOT_USERNAME"):
            os.environ[line.partition("=")[0]]=line.partition("=")[2].strip()
    os.environ.update(TEST_MODE="false",WEBHOOK_URL="",MINI_APP_URL="")
    import importlib
    importlib.reload(b)
    main()
