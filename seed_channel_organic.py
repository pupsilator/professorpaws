"""Fill the channel with organic content: quizzes, theory, CTA. Source-tagged links."""
import os
import time
import requests

TOKEN = os.environ["BOT_TOKEN"]
API = f"https://api.telegram.org/bot{TOKEN}"
CH = "@professorkitten"
BOT = "https://t.me/profpaws_bot"

import content


def msg(text, buttons=None):
    payload = {"chat_id": CH, "text": text, "disable_web_page_preview": True}
    if buttons:
        payload["reply_markup"] = {"inline_keyboard": buttons}
    r = requests.post(f"{API}/sendMessage", json=payload, timeout=20)
    print("msg", r.status_code, r.json().get("ok"), r.json().get("description", ""))
    return r.json()


def poll(q, opts, correct, explain):
    r = requests.post(f"{API}/sendPoll", json={
        "chat_id": CH, "question": q[:255], "options": opts,
        "type": "quiz", "correct_option_id": correct,
        "explanation": explain, "is_anonymous": True,
    }, timeout=20)
    print("poll", r.status_code, r.json().get("ok"), r.json().get("description", ""))
    return r.json()


def main():
    # 1. Welcome + CTA (pinned later)
    r = msg(
        "Professor Paws на связи 🐱\n\n"
        "Здесь каждый день бесплатные опросы по ОГЭ, ЕГЭ и английскому.\n"
        "А в приложении — короткие уроки, практика и прогресс.\n\n"
        "Первый урок бесплатно. Попробуй — это 5 минут.",
        buttons=[[{"text": "Открыть приложение", "url": f"{BOT}?start=channel"}]],
    )
    welcome_id = r.get("result", {}).get("message_id")

    # 2. Quizzes: 3 per direction
    picks = [
        ("oge", 1), ("oge", 2), ("oge", 3),
        ("ege", 1), ("ege", 2), ("ege", 3),
        ("eng", 1), ("eng", 2), ("eng", 3),
    ]
    for direction, lesson_index in picks:
        d = content.DIRECTIONS[direction]
        lesson = d["lessons"][lesson_index]
        q = lesson["quiz"][0]
        label = {"oge": "ОГЭ", "ege": "ЕГЭ", "eng": "English"}[direction]
        poll(f"{label} · {lesson['title']}\n\n{q['q']}", q["options"], q["answer"], q["explain"])
        time.sleep(1)

    # 3. Theory post
    msg(
        "💡 Как заниматься 5 минут в день и не бросить\n\n"
        "1. Один урок — это 3 карточки теории и 3 вопроса. Больше не нужно.\n"
        "2. Делай в одно и то же время: утром за кофе или перед сном.\n"
        "3. Не перескакивай: сначала ОГЭ/ЕГЭ/English — одно направление.\n"
        "4. Ошибся — прочитай разбор. Именно ошибки дают рост.\n\n"
        "В приложении серия дней и XP — видно, что двигаешься.",
        buttons=[[{"text": "Начать с первого урока", "url": f"{BOT}?start=channel"}]],
    )

    # 4. Programming post (new direction)
    msg(
        "🆕 Теперь в приложении — программирование с нуля\n\n"
        "Python, Rust и C++ простыми словами: что такое программа, переменная, "
        "цикл. С практикой и автопроверкой — бот подскажет, где ошибка.\n\n"
        "Идеально, если давно хотел попробовать код, но не знал, с чего начать.",
        buttons=[[{"text": "Попробовать Python", "url": f"{BOT}?start=channel_prog"}]],
    )

    # 5. Pin welcome
    if welcome_id:
        r = requests.post(f"{API}/pinChatMessage", json={
            "chat_id": CH, "message_id": welcome_id, "disable_notification": True,
        }, timeout=20)
        print("pin", r.status_code, r.json().get("ok"), r.json().get("description", ""))


if __name__ == "__main__":
    main()
