"""HTML dashboard: all clients, their progress, subscriptions and payments."""
from datetime import datetime

from db import db, now_iso

DIR_NAMES = {"oge": "ОГЭ", "ege": "ЕГЭ", "eng": "Английский",
             "python": "Python", "rust": "Rust", "cpp": "C++"}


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
                days = max(0, int((exp - datetime.now()).total_seconds() // 86400))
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


def render_html() -> str:
    rows = collect()
    total = len(rows)
    active_subs = sum(1 for r in rows if r["sub_active"])
    paying = sum(1 for r in rows if r["pay"]["count"] > 0)
    total_stars = sum(r["pay"]["stars"] for r in rows)

    def prog_cells(r):
        out = []
        for key in ["oge", "ege", "eng", "python", "rust", "cpp"]:
            p = r["profiles"].get(key)
            if not p:
                out.append('<td class="mut">—</td>')
                continue
            out.append(
                f'<td><b>{p.get("lessons_done", 0)}</b>'
                f'<span class="mut"> · XP {p.get("xp", 0)} · серия {p.get("streak", 0)}</span></td>'
            )
        return "".join(out)

    body = []
    for r in rows:
        name = _e(r["first_name"]) or "—"
        username = ("@" + r["username"]) if r["username"] else ""
        sub = "✅ активна" if r["sub_active"] else ("⌛ истекла" if r["sub"] else "—")
        if r["sub_active"]:
            sub += f' <span class="mut">{r["days_left"]} дн.</span>'
        body.append(
            f"<tr>"
            f"<td>{name}<br><span class='mut'>{username}</span></td>"
            f"<td class='mut'>{r['user_id']}</td>"
            f"<td>{prog_cells(r)}</td>"
            f"<td>{sub}</td>"
            f"<td>{r['pay']['count']}<br><span class='mut'>{r['pay']['stars']} ★</span></td>"
            f"<td class='mut'>{_e(r['source'])}</td>"
            f"<td class='mut'>{_e((r['last_seen'] or '')[:16])}</td>"
            f"</tr>"
        )

    return f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Прогресс клиентов — Professor Paws</title>
<style>
body{{background:#0F172A;color:#F1F5F9;font-family:-apple-system,Segoe UI,Roboto,sans-serif;margin:0;padding:20px}}
h1{{font-size:20px;margin:0 0 4px}} .sub{{color:#64748B;font-size:12px;margin-bottom:16px}}
.cards{{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px}}
.card{{background:#16213c;border:1px solid rgba(99,102,241,.18);border-radius:12px;padding:12px 16px;min-width:120px}}
.card .v{{font-size:22px;font-weight:800}} .card .l{{color:#64748B;font-size:11px;text-transform:uppercase;letter-spacing:.4px}}
table{{width:100%;border-collapse:collapse;font-size:13px;background:#111c33;border-radius:12px;overflow:hidden}}
th,td{{padding:10px 12px;text-align:left;border-bottom:1px solid rgba(99,102,241,.1);vertical-align:top}}
th{{color:#94A3B8;font-size:11px;text-transform:uppercase;letter-spacing:.4px;background:#0d1730}}
tr:hover td{{background:rgba(99,102,241,.06)}}
.mut{{color:#64748B;font-size:11px}}
.empty{{color:#64748B;padding:30px;text-align:center}}
</style></head><body>
<h1>Прогресс клиентов</h1>
<div class="sub">Обновлено {now_iso()} · данные SQLite</div>
<div class="cards">
  <div class="card"><div class="v">{total}</div><div class="l">Всего пользователей</div></div>
  <div class="card"><div class="v">{active_subs}</div><div class="l">Активных подписок</div></div>
  <div class="card"><div class="v">{paying}</div><div class="l">Платящих</div></div>
  <div class="card"><div class="v">{total_stars}</div><div class="l">Stars получено</div></div>
</div>
<table>
<thead><tr>
<th>Клиент</th><th>ID</th><th>Прогресс (уроки)</th><th>Подписка</th><th>Платежи</th><th>Источник</th><th>Был(а)</th>
</tr></thead>
<tbody>
{''.join(body) if body else '<tr><td colspan="7" class="empty">Пока нет пользователей</td></tr>'}
</tbody></table>
</body></html>"""
