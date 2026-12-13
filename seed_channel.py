"""Publish a few free quiz posts to the channel (traffic funnel)."""
import os
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ.get("CHANNEL_LINK", "https://t.me/professorkitten")
API = f"https://api.telegram.org/bot{TOKEN}"


def send_message(text, disable_preview=True):
    r = requests.post(f"{API}/sendMessage", json={
        "chat_id": "@professorkitten", "text": text,
        "disable_web_page_preview": disable_preview,
    }, timeout=20)
    print("message:", r.status_code, r.json().get("ok"))
    return r.json()


def send_poll(question, options, correct_id, explanation):
    r = requests.post(f"{API}/sendPoll", json={
        "chat_id": "@professorkitten",
        "question": question[:255],
        "options": options,
        "type": "quiz",
        "correct_option_id": correct_id,
        "explanation": explanation,
        "is_anonymous": True,
        "allows_multiple_answers": False,
    }, timeout=20)
    print("poll:", r.status_code, r.json().get("ok"), r.json().get("description", ""))
    return r.json()


def main():
    send_message(
        "Professor Paws на связи 🐱\n\n"
        "Здесь каждый день — бесплатные опросы по ОГЭ, ЕГЭ и английскому.\n"
        "А в приложении — полные уроки с теорией и разбором.\n\n"
        "Первый урок бесплатно: @profpaws_bot"
    )

    send_poll(
        "ОГЭ · Математика. Вычислите: 2/5 + 3/4",
        ["5/9", "5/20", "23/20", "6/9"],
        2,
        "Приводим к общему знаменателю 20: 8/20 + 15/20 = 23/20.",
    )
    send_poll(
        "ЕГЭ · Математика. Чему равен log₂ 16?",
        ["2", "4", "8", "16"],
        1,
        "2⁴ = 16, значит log₂ 16 = 4.",
    )
    send_poll(
        "English. She ___ to school every day.",
        ["go", "goes", "is going", "going"],
        1,
        "Present Simple, 3-е лицо: goes.",
    )
    send_message(
        "Хочешь больше? В приложении — уроки по 5 минут с разбором каждой ошибки.\n"
        "Первый урок бесплатно → @profpaws_bot"
    )


if __name__ == "__main__":
    main()
