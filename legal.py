"""Legal pages: offer and privacy. Rendered as plain HTML."""
from aiohttp import web

OFFER_HTML = """<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Публичная оферта — Professor Paws</title>
<style>body{background:#0F172A;color:#F1F5F9;font-family:-apple-system,Segoe UI,Roboto,sans-serif;
max-width:720px;margin:0 auto;padding:24px 18px;line-height:1.65;font-size:15px}
h1{font-size:22px;margin-bottom:6px}h2{font-size:17px;margin:22px 0 8px;color:#A5B4FC}
p,li{color:#CBD5E1}a{color:#818CF8}.muted{color:#64748B;font-size:13px}</style></head><body>
<h1>Публичная оферта</h1>
<p class="muted">Редакция от 13 декабря 2026 г.</p>
<h2>1. Общие положения</h2>
<p>Настоящая оферта регулирует отношения между самозанятым (плательщик налога на профессиональный доход)
(далее — Исполнитель) и пользователем (далее — Пользователь) сервиса Professor Paws.</p>
<h2>2. Предмет</h2>
<p>Исполнитель предоставляет Пользователю доступ к цифровым образовательным материалам:
урокам с теорией и практикой по направлениям ОГЭ, ЕГЭ, английский язык, а также базовым курсам программирования (Python, Rust, C++).</p>
<h2>3. Стоимость и оплата</h2>
<p>Оплата производится в Telegram Stars. Стоимость тарифов указана в приложении перед оплатой.
Оплата означает полное согласие с условиями настоящей оферты.</p>
<h2>4. Порядок оказания услуг</h2>
<p>Доступ активируется автоматически после подтверждения оплаты. Срок доступа указан в тарифе.
Доступ предоставляется в приложении внутри Telegram.</p>
<h2>5. Возврат средств</h2>
<p>Если оплата прошла, а доступ не был предоставлен, Пользователь может обратиться в поддержку
через команду /paysupport в боте. Возврат рассматривается в течение 24 часов.</p>
<h2>6. Ответственность</h2>
<p>Исполнитель не гарантирует конкретный результат экзамена и не заменяет систематическое обучение.
Материалы носят образовательный характер.</p>
<h2>7. Контакты</h2>
<p>Поддержка: команда /paysupport в боте Professor Paws.</p>
<p class="muted">Самозанятый, НПД. Данный документ носит информационный характер и не является
юридической консультацией.</p>
</body></html>"""

PRIVACY_HTML = """<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Политика конфиденциальности — Professor Paws</title>
<style>body{background:#0F172A;color:#F1F5F9;font-family:-apple-system,Segoe UI,Roboto,sans-serif;
max-width:720px;margin:0 auto;padding:24px 18px;line-height:1.65;font-size:15px}
h1{font-size:22px;margin-bottom:6px}h2{font-size:17px;margin:22px 0 8px;color:#A5B4FC}
p,li{color:#CBD5E1}a{color:#818CF8}.muted{color:#64748B;font-size:13px}</style></head><body>
<h1>Политика конфиденциальности</h1>
<p class="muted">Редакция от 13 декабря 2026 г.</p>
<h2>1. Какие данные обрабатываются</h2>
<p>Telegram ID, имя и username из профиля Telegram; прогресс обучения; сведения об оплатах.
Данные о платежах обрабатываются платёжной инфраструктурой Telegram.</p>
<h2>2. Зачем</h2>
<p>Для предоставления доступа к урокам, сохранения прогресса, отображения статуса подписки
и ответов на обращения в поддержку.</p>
<h2>3. Основание</h2>
<p>Обработка осуществляется на основании согласия Пользователя, выраженного при использовании
сервиса, и в соответствии с Федеральным законом № 152-ФЗ «О персональных данных».</p>
<h2>4. Хранение и защита</h2>
<p>Данные хранятся на защищённом сервере. Доступ к ним ограничен. Данные не передаются третьим лицам,
кроме случая, когда это требуется для проведения платежа через Telegram.</p>
<h2>5. Ваши права</h2>
<p>Пользователь вправе запросить удаление своих данных через поддержку (/paysupport в боте).
Данные удаляются в течение 30 дней.</p>
<h2>6. Контакты</h2>
<p>Поддержка: команда /paysupport в боте Professor Paws.</p>
</body></html>"""


async def offer(request):
    return web.Response(text=OFFER_HTML, content_type="text/html", charset="utf-8")


async def privacy(request):
    return web.Response(text=PRIVACY_HTML, content_type="text/html", charset="utf-8")
