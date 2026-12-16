"""HTML dashboard: all clients, funnel metrics by source, retention, subscriptions and payments."""
from datetime import datetime

from db import db, now_iso

DIR_NAMES = {
    "oge": "ОГЭ",
    "ege": "ЕГЭ",
    "eng": "English",
    "python": "Python",
    "rust": "Rust",
    "cpp": "C++",
}


def collect():
    with db() as conn:
        users = conn.execute(
            "SELECT user_id, username, first_name, source, created_at, last_seen FROM users ORDER BY last_seen DESC"
        ).fetchall()
        profiles = conn.execute("SELECT * FROM profiles").fetchall()
        subs = {r["user_id"]: dict(r) for r in conn.execute("SELECT * FROM subscriptions")}
        pays = conn.execute(
            "SELECT user_id, COUNT(*) c, COALESCE(SUM(stars),0) s FROM payments GROUP BY user_id"
        ).fetchall()
        events = conn.execute(
            "SELECT user_id, event, COUNT(*) c FROM events GROUP BY user_id, event"
        ).fetchall()

    prof_map = {}
    for p in profiles:
        prof_map.setdefault(p["user_id"], {})[p["direction"]] = dict(p)

    pay_map = {r["user_id"]: {"count": r["c"], "stars": r["s"]} for r in pays}
    ev_map = {}
    for e in events:
        ev_map.setdefault(e["user_id"], {})[e["event"]] = e["c"]

    rows = []
    for u in users:
        uid = u["user_id"]
        sub = subs.get(uid)
        active = False
        days = 0
        if sub:
            try:
                exp = datetime.fromisoformat(sub["expires_at"])
                active = exp > datetime.now()
                days = max(0, int(-(-(exp - datetime.now()).total_seconds() // 86400)))
            except (ValueError, KeyError):
                pass
        rows.append({
            "user_id": uid,
            "username": u["username"],
            "first_name": u["first_name"],
            "source": u["source"] or "direct",
            "created_at": u["created_at"],
            "last_seen": u["last_seen"],
            "profiles": prof_map.get(uid, {}),
            "sub": sub,
            "sub_active": active,
            "days_left": days,
            "pay": pay_map.get(uid, {"count": 0, "stars": 0}),
            "events": ev_map.get(uid, {}),
        })
    return rows


def _e(s):
    return (str(s) if s is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _pct(part: int, whole: int) -> str:
    return f"{round(part / whole * 100)}%" if whole else "0%"


def render_html() -> str:
    rows = collect()
    total = len(rows)
    onboarded = sum(1 for r in rows if r["events"].get("onboarding_done", 0) > 0 or r["profiles"])
    aha_users = sum(1 for r in rows if r["events"].get("aha", 0) > 0)
    paywall_users = sum(1 for r in rows if r["events"].get("paywall_view", 0) > 0)
    paying_or_test = sum(1 for r in rows if r["events"].get("pay", 0) > 0 or r["pay"]["count"] > 0)
    real_paying = sum(1 for r in rows if r["pay"]["count"] > 0)
    returned_users = sum(1 for r in rows if r["events"].get("return_d1", 0) > 0)
    active_subs = sum(1 for r in rows if r["sub_active"])
    total_stars = sum(r["pay"]["stars"] for r in rows)

    sources = {}
    for r in rows:
        src = r["source"]
        s = sources.setdefault(src, {"users": 0, "aha": 0, "paywall": 0, "pay": 0, "stars": 0})
        s["users"] += 1
        if r["events"].get("aha", 0) > 0:
            s["aha"] += 1
        if r["events"].get("paywall_view", 0) > 0:
            s["paywall"] += 1
        if r["pay"]["count"] > 0 or r["events"].get("pay", 0) > 0:
            s["pay"] += 1
        s["stars"] += r["pay"]["stars"]

    source_rows = []
    for src, s in sorted(sources.items(), key=lambda x: (-x[1]["pay"], -x[1]["aha"], -x[1]["users"])):
        source_rows.append(
            f"<tr>"
            f"<td><span class='pill'>{_e(src)}</span></td>"
            f"<td><b>{s['users']}</b></td>"
            f"<td>{s['aha']} <span class='mut'>({_pct(s['aha'], s['users'])})</span></td>"
            f"<td>{s['paywall']} <span class='mut'>({_pct(s['paywall'], s['users'])})</span></td>"
            f"<td><b>{s['pay']}</b> <span class='mut'>({_pct(s['pay'], s['users'])})</span></td>"
            f"<td>{s['stars']} ★</td>"
            f"</tr>"
        )

    def prog_pills(r):
        out = []
        for key in ["oge", "ege", "eng", "python", "rust", "cpp"]:
            p = r["profiles"].get(key)
            if not p:
                continue
            done = p.get("lessons_done", 0)
            xp = p.get("xp", 0)
            streak = p.get("streak", 0)
            if done == 0 and xp == 0 and streak == 0:
                continue
            out.append(
                f'<span class="pill"><b>{DIR_NAMES[key]}</b>: {done} ур. · {xp} XP · 🔥{streak}</span>'
            )
        return "".join(out) if out else '<span class="mut">пока не начинал(а)</span>'

    body = []
    for r in rows:
        name = _e(r["first_name"]) or "—"
        username = ("@" + _e(r["username"])) if r["username"] else ""
        if r["sub_active"]:
            test_tag = " <span class='mut'>(тест)</span>" if r["sub"] and r["sub"].get("is_test") else ""
            sub = f'<span class="ok">✅ активна</span>{test_tag}<br><span class="mut">{r["days_left"]} дн.</span>'
        elif r["sub"]:
            sub = '<span class="warn">⌛ истекла</span>'
        else:
            sub = '<span class="mut">—</span>'

        body.append(
            f"<tr>"
            f"<td><b>{name}</b><br><span class='mut'>{username or 'без username'}</span></td>"
            f"<td class='mut'>{r['user_id']}</td>"
            f"<td><div class='pills'>{prog_pills(r)}</div></td>"
            f"<td>{sub}</td>"
            f"<td>{r['pay']['count']}<br><span class='mut'>{r['pay']['stars']} ★</span></td>"
            f"<td><span class='pill'>{_e(r['source'])}</span></td>"
            f"<td class='mut'>{_e((r['last_seen'] or '')[:16].replace('T', ' '))}</td>"
            f"</tr>"
        )

    return f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Воронка и клиенты — Professor Paws</title>
<style>
:root{{--bg:#0B1120;--card:#131C31;--line:rgba(99,102,241,.16);--text:#F1F5F9;--mut:#64748B}}
body{{background:var(--bg);color:var(--text);font-family:-apple-system,Segoe UI,Roboto,sans-serif;margin:0;padding:24px}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:15px;margin:20px 0 10px;color:#CBD5E1}}
.sub{{color:var(--mut);font-size:12px;margin-bottom:18px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(135px,1fr));gap:10px;margin-bottom:18px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px}}
.card .v{{font-size:22px;font-weight:800}} .card .l{{color:var(--mut);font-size:11px;text-transform:uppercase;letter-spacing:.4px;margin-top:3px}}
.card .p{{color:#818CF8;font-size:12px;font-weight:700;margin-top:2px}}
.table-wrap{{overflow-x:auto;border:1px solid var(--line);border-radius:14px;background:#10172A;margin-bottom:18px}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th,td{{padding:11px 13px;text-align:left;border-bottom:1px solid rgba(99,102,241,.1);vertical-align:top}}
th{{color:#94A3B8;font-size:11px;text-transform:uppercase;letter-spacing:.4px;background:#0d1426;white-space:nowrap}}
tr:hover td{{background:rgba(99,102,241,.06)}}
.pills{{display:flex;flex-wrap:wrap;gap:5px}}
.pill{{display:inline-block;background:rgba(99,102,241,.12);border:1px solid rgba(99,102,241,.22);border-radius:8px;padding:3px 8px;font-size:11.5px;color:#CBD5E1;white-space:nowrap}}
.ok{{color:#4ADE80;font-weight:600}} .warn{{color:#FBBF24;font-weight:600}}
.mut{{color:var(--mut);font-size:11px}}
.empty{{color:var(--mut);padding:32px;text-align:center}}
</style></head><body>
<h1>Professor Paws · Воронка и выручка</h1>
<div class="sub">Обновлено {now_iso().replace('T', ' ')} · данные SQLite</div>
<div class="cards">
  <div class="card"><div class="v">{total}</div><div class="l">Start (всего)</div><div class="p">100%</div></div>
  <div class="card"><div class="v">{onboarded}</div><div class="l">Выбрали курс</div><div class="p">{_pct(onboarded, total)}</div></div>
  <div class="card"><div class="v">{aha_users}</div><div class="l">Прошли урок (Aha)</div><div class="p">{_pct(aha_users, total)}</div></div>
  <div class="card"><div class="v">{paywall_users}</div><div class="l">Видели пейвол</div><div class="p">{_pct(paywall_users, total)}</div></div>
  <div class="card"><div class="v">{paying_or_test}</div><div class="l">Оплатили (с тест.)</div><div class="p">{_pct(paying_or_test, total)}</div></div>
  <div class="card"><div class="v">{returned_users}</div><div class="l">Вернулись (D1+)</div><div class="p">{_pct(returned_users, total)}</div></div>
  <div class="card"><div class="v">{active_subs}</div><div class="l">Активных подписок</div><div class="p">плат: {real_paying}</div></div>
  <div class="card"><div class="v">{total_stars} ★</div><div class="l">Stars получено</div></div>
</div>
<h2>Воронка по источникам трафика</h2>
<div class="table-wrap"><table>
<thead><tr><th>Источник</th><th>Start</th><th>Aha (урок)</th><th>Пейвол</th><th>Оплат</th><th>Выручка</th></tr></thead>
<tbody>
{''.join(source_rows) if source_rows else '<tr><td colspan="6" class="empty">Нет данных</td></tr>'}
</tbody></table></div>
<h2>Пользователи</h2>
<div class="table-wrap"><table>
<thead><tr>
<th>Клиент</th><th>ID</th><th>Прогресс по курсам</th><th>Подписка</th><th>Платежи</th><th>Источник</th><th>Был(а)</th>
</tr></thead>
<tbody>
{''.join(body) if body else '<tr><td colspan="7" class="empty">Пока нет пользователей</td></tr>'}
</tbody></table></div>
</body></html>"""
