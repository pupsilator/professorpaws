"""First-touch cohorts. An ad start means /start, not an impression or a link click."""
import db
from datetime import datetime

ADS = {"tg500_a":"oge", "tg500_b":"oge", "short_py":"python", "short_oge":"oge"}


def record(uid, code, new):
    with db.db() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS campaigns(
            uid INTEGER,code TEXT, arrived TEXT, fresh INTEGER,
            PRIMARY KEY(uid,code))""")
        c.execute("INSERT OR IGNORE INTO campaigns VALUES (?,?,?,?)",
                  (uid,code,datetime.now().isoformat(timespec="seconds"),int(new)))


def report(admins):
    lines=["Первые запуски по метке · без администраторов"]
    with db.db() as c:
        if not c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='campaigns'").fetchone():
            return "Пока нет запусков по рекламным меткам."
        for code in ADS:
            rows=c.execute("""
                SELECT uid, fresh,
                EXISTS(SELECT 1 FROM lesson_progress l WHERE l.user_id=a.uid AND l.completed_at>=a.arrived),
                EXISTS(SELECT 1 FROM events e WHERE e.user_id=a.uid AND e.event='checkout_click' AND e.created_at>=a.arrived),
                (SELECT SUM(stars) FROM payments p WHERE p.user_id=a.uid AND p.created_at>=a.arrived AND p.stars>0)
                FROM campaigns a WHERE code=?""",(code,)).fetchall()
            real=[r for r in rows if r[0] not in admins]
            new=[r for r in real if r[1]]
            lines.append(f"{code} · новых {len(new)}, вернулись {len(real)-len(new)}\n"
                         f"Урок {sum(r[2] for r in new)} · выбор тарифа {sum(r[3] for r in new)} · "
                         f"покупатели {sum(bool(r[4]) for r in new)} · {sum(r[4] or 0 for r in new)} ⭐")
    return "\n\n".join(lines)+"\n\nДействия и начисления за всё время по новым пользователям, до возвратов."

