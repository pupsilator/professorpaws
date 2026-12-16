"""Generate a 20-day batch of vertical 1080x1920 Shorts / TikTok / Reels MP4 videos."""
import asyncio
import subprocess
import tempfile
import textwrap
from pathlib import Path

import edge_tts
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont

import content

OUT_DIR = Path("shorts_out")
MASCOT_PATH = Path("webapp/assets/mascot.jpg")
FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
W, H = 1080, 1920
FPS = 30
VOICE = "ru-RU-DmitryNeural"

CURATED_SPECS = [
    {
        "slug": "01_oge_fractions",
        "direction": "oge",
        "lesson_idx": 0,
        "quiz_idx": 0,
        "badge": "ОГЭ · МАТЕМАТИКА",
        "hook": "Эту задачу с ОГЭ путают чаще всего",
        "voice_intro": "Эту задачу с ОГЭ путают 70 процентов учеников. Смотри на экран и успей посчитать за 3 секунды.",
        "voice_cta": "Полный курс на 120 уроков — в Телеграм боте Профессор Поз. Ссылка в профиле.",
        "title": "Разбор задачи ОГЭ за 15 секунд — проверь себя!",
        "tags": "#огэ #огэматематика #математика #подготовкакэкзаменам #учеба",
    },
    {
        "slug": "02_ege_algebra",
        "direction": "ege",
        "lesson_idx": 0,
        "quiz_idx": 0,
        "badge": "ЕГЭ · ПРОФИЛЬ",
        "hook": "Реши это задание ЕГЭ за 3 секунды",
        "voice_intro": "Проверь себя на задании из профильного ЕГЭ. Какой ответ правильный? Думай быстрее!",
        "voice_cta": "Ещё 30 уроков по профилю ЕГЭ с разбором ошибок — в боте Профессор Поз.",
        "title": "ЕГЭ профиль за 15 секунд — успеешь решить?",
        "tags": "#егэ #егэматематика #егэпрофиль #математика #экзамены",
    },
    {
        "slug": "03_english_phrasal",
        "direction": "eng",
        "lesson_idx": 0,
        "quiz_idx": 0,
        "badge": "ENGLISH · ЛОВУШКА",
        "hook": "Не попадись на этой ловушке в английском",
        "voice_intro": "Эта ошибка в английском стоит баллов на экзамене. Какой вариант правильный?",
        "voice_cta": "Учи английский по 5 минут в день в Телеграме — бот Профессор Поз.",
        "title": "Ловушка в английском: какой вариант верный?",
        "tags": "#английский #english #егэанглийский #огэанглийский #учуанглийский",
    },
    {
        "slug": "04_python_start",
        "direction": "python",
        "lesson_idx": 0,
        "quiz_idx": 1,
        "badge": "PYTHON С НУЛЯ",
        "hook": "Первая строка кода на Python за 15 секунд",
        "voice_intro": "Хочешь начать программировать на Пайтон с нуля? Ответь на первый вопрос программиста.",
        "voice_cta": "Практика Python, Rust и C++ с автопроверкой кода — в боте Профессор Поз.",
        "title": "Python с нуля: ответишь на первый вопрос?",
        "tags": "#python #питон #программирование #кодснуля #айти",
    },
    {
        "slug": "05_oge_percent",
        "direction": "oge",
        "lesson_idx": 0,
        "quiz_idx": 1,
        "badge": "ОГЭ · ПРОЦЕНТЫ",
        "hook": "Сколько процентов составляет 15 от 60?",
        "voice_intro": "Простая задача на проценты, в которой ошибаются на экзамене. Успей ответить до конца таймера.",
        "voice_cta": "Готовься по 5 минут в день в Телеграм боте Профессор Поз.",
        "title": "Сколько процентов 15 от 60? Проверь себя на ОГЭ",
        "tags": "#огэ #проценты #математика #школьники #егэ",
    },
]

DIR_META = {
    "oge": ("ОГЭ · МАТЕМАТИКА", "Быстрая разминка к ОГЭ за 15 секунд", "#огэ #огэматематика #математика #школа"),
    "ege": ("ЕГЭ · ПРОФИЛЬ", "Справишься с задачей ЕГЭ за 3 секунды?", "#егэ #егэпрофиль #математика #экзамены"),
    "eng": ("ENGLISH · ЭКЗАМЕН", "Проверь свой английский за 15 секунд", "#английский #english #егэанглийский #грамматика"),
    "python": ("PYTHON С НУЛЯ", "Вопрос для начинающих в Python", "#python #питон #программирование #айти"),
    "rust": ("RUST С НУЛЯ", "Угадай, как работает код на Rust", "#rust #программирование #код #айти"),
    "cpp": ("C++ С НУЛЯ", "Проверь базу C++ за 15 секунд", "#cpp #cplusplus #программирование #код"),
}


def build_specs(target_count: int = 20) -> list[dict]:
    specs = list(CURATED_SPECS)
    used = {(s["direction"], s["lesson_idx"], s["quiz_idx"]) for s in specs}
    order = ["ege", "eng", "python", "oge", "rust", "cpp"]

    for lesson_idx in range(1, 15):
        for d_key in order:
            if len(specs) >= target_count:
                return specs
            d = content.DIRECTIONS.get(d_key)
            if not d or lesson_idx >= len(d["lessons"]):
                continue
            lesson = d["lessons"][lesson_idx]
            for q_idx, q in enumerate(lesson.get("quiz", [])):
                if (d_key, lesson_idx, q_idx) in used:
                    continue
                if len(q["q"]) > 95 or any(len(o) > 36 for o in q["options"]):
                    continue
                badge, hook, tags = DIR_META[d_key]
                num = len(specs) + 1
                specs.append({
                    "slug": f"{num:02d}_{d_key}_{lesson_idx+1}",
                    "direction": d_key,
                    "lesson_idx": lesson_idx,
                    "quiz_idx": q_idx,
                    "badge": badge,
                    "hook": hook,
                    "voice_intro": f"{hook}. Тема: {lesson['title']}. Выбери правильный вариант за 3 секунды.",
                    "voice_cta": "Ещё больше разборов и задач — в Телеграм боте Профессор Поз.",
                    "title": f"{d['name']}: {lesson['title']} — тест за 15 секунд",
                    "tags": tags + " #профессорпоз",
                })
                used.add((d_key, lesson_idx, q_idx))
                break
    return specs


def _font(path: str, size: int):
    return ImageFont.truetype(path, size)


def _draw_rounded(draw: ImageDraw.ImageDraw, xy, radius, fill, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def _draw_wrapped(draw, text, x, y, max_chars, font, fill, line_gap=12):
    lines = []
    for para in str(text).split("\n"):
        lines.extend(textwrap.wrap(para, width=max_chars) or [""])
    cy = y
    for line in lines:
        draw.text((x, cy), line, font=font, fill=fill)
        bbox = draw.textbbox((x, cy), line, font=font)
        cy += (bbox[3] - bbox[1]) + line_gap
    return cy


def _base_canvas() -> Image.Image:
    img = Image.new("RGB", (W, H), (11, 17, 32))
    draw = ImageDraw.Draw(img)
    for i in range(18):
        r = 460 - i * 22
        c = (30 + i * 2, 27 + i * 2, 75 + i * 4)
        draw.ellipse((W // 2 - r, -180 - r // 2, W // 2 + r, 280 + r // 2), fill=c)
    return img


def render_slide(spec: dict, q: dict, phase: str, countdown: int = 3) -> Image.Image:
    img = _base_canvas()
    draw = ImageDraw.Draw(img)

    if MASCOT_PATH.exists():
        m = Image.open(MASCOT_PATH).convert("RGB").resize((136, 136), Image.LANCZOS)
        mask = Image.new("L", (136, 136), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, 136, 136), radius=34, fill=255)
        img.paste(m, (76, 120), mask)

    draw.text((236, 136), "Professor Paws", font=_font(FONT_BOLD, 44), fill=(248, 250, 252))
    draw.text((238, 196), "5 минут в день · Telegram", font=_font(FONT_REG, 28), fill=(148, 163, 184))

    _draw_rounded(draw, (76, 300, 620, 368), 34, fill=(49, 46, 129), outline=(129, 140, 248), width=2)
    draw.text((108, 314), spec["badge"], font=_font(FONT_BOLD, 30), fill=(199, 210, 254))

    y = _draw_wrapped(draw, spec["hook"], 76, 405, 22, _font(FONT_BOLD, 52), (248, 250, 252), line_gap=14)

    q_top = max(y + 26, 560)
    _draw_rounded(draw, (64, q_top, W - 64, q_top + 250), 34, fill=(19, 30, 54), outline=(99, 102, 241), width=3)
    _draw_wrapped(draw, q["q"], 102, q_top + 38, 26, _font(FONT_BOLD, 40), (241, 245, 249), line_gap=12)

    opt_y = q_top + 286
    letters = ["A", "B", "C", "D"]
    for idx, opt in enumerate(q["options"][:4]):
        is_ans = idx == q["answer"]
        fill = (19, 30, 54)
        outline = (67, 56, 202)
        k_fill = (49, 46, 129)
        k_txt = (199, 210, 254)
        txt_fill = (241, 245, 249)
        if phase in ("reveal", "cta"):
            if is_ans:
                fill = (20, 83, 45)
                outline = (34, 197, 94)
                k_fill = (34, 197, 94)
                k_txt = (5, 46, 22)
                txt_fill = (255, 255, 255)
            else:
                fill = (15, 23, 42)
                outline = (51, 65, 85)
                txt_fill = (100, 116, 139)

        _draw_rounded(draw, (64, opt_y, W - 64, opt_y + 116), 26, fill=fill, outline=outline, width=3)
        _draw_rounded(draw, (88, opt_y + 24, 156, opt_y + 92), 18, fill=k_fill)
        draw.text((111, opt_y + 34), letters[idx], font=_font(FONT_BOLD, 34), fill=k_txt)
        opt_short = opt if len(opt) <= 34 else opt[:31] + "..."
        draw.text((184, opt_y + 36), opt_short, font=_font(FONT_BOLD, 32), fill=txt_fill)
        opt_y += 136

    if phase == "question":
        _draw_rounded(draw, (64, 1500, W - 64, 1640), 32, fill=(30, 27, 75), outline=(129, 140, 248), width=3)
        draw.text((110, 1538), f"Ответ через {countdown}...", font=_font(FONT_BOLD, 44), fill=(199, 210, 254))
        bar_w = int((W - 220) * (countdown / 3.0))
        _draw_rounded(draw, (110, 1605, 110 + max(30, bar_w), 1622), 8, fill=(129, 140, 248))
    elif phase in ("reveal", "cta"):
        _draw_rounded(draw, (64, 1455, W - 64, 1665), 32, fill=(19, 30, 54), outline=(34, 197, 94), width=3)
        exp = q["explain"] if len(q["explain"]) <= 115 else q["explain"][:112] + "..."
        _draw_wrapped(draw, "Разбор: " + exp, 98, 1482, 34, _font(FONT_REG, 32), (226, 232, 240), line_gap=10)

    _draw_rounded(draw, (64, 1705, W - 64, 1835), 32, fill=(79, 70, 229))
    draw.text((130, 1732), "120 уроков в Telegram: @profpaws_bot", font=_font(FONT_BOLD, 38), fill=(255, 255, 255))
    draw.text((225, 1784), "1-й урок бесплатно · ссылка в профиле", font=_font(FONT_REG, 28), fill=(224, 231, 255))

    return img


def _tts_sync(text: str, out_mp3: Path, ffmpeg_exe: str):
    """Try Edge neural TTS; fall back to offline Windows Russian SAPI (Irina)."""
    try:
        async def _edge():
            comm = edge_tts.Communicate(text, VOICE, rate="+10%")
            await comm.save(str(out_mp3))
        asyncio.run(_edge())
        if out_mp3.exists() and out_mp3.stat().st_size > 500:
            return
    except Exception:
        pass

    wav_path = out_mp3.with_suffix(".wav")
    safe_txt = text.replace("'", " ").replace('"', " ")
    ps_cmd = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        "$s.SelectVoice('Microsoft Irina Desktop'); "
        "$s.Rate = 2; "
        f"$s.SetOutputToWaveFile('{wav_path}'); "
        f"$s.Speak('{safe_txt}'); "
        "$s.Dispose()"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], check=True, capture_output=True)
    subprocess.run(
        [ffmpeg_exe, "-y", "-i", str(wav_path), "-c:a", "libmp3lame", "-q:a", "3", str(out_mp3)],
        check=True, capture_output=True,
    )


def _media_duration(ffmpeg_exe: str, path: Path) -> float:
    res = subprocess.run([ffmpeg_exe, "-i", str(path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    for line in res.stderr.splitlines():
        if "Duration:" in line:
            t = line.split("Duration:", 1)[1].split(",", 1)[0].strip()
            h, m, s = t.split(":")
            return int(h) * 3600 + int(m) * 60 + float(s)
    return 4.0


def build_video(spec: dict, ffmpeg_exe: str) -> Path:
    d = content.DIRECTIONS[spec["direction"]]
    lesson = d["lessons"][spec["lesson_idx"]]
    q = lesson["quiz"][spec["quiz_idx"]]

    OUT_DIR.mkdir(exist_ok=True)
    out_mp4 = OUT_DIR / f"{spec['slug']}.mp4"
    if out_mp4.exists() and out_mp4.stat().st_size > 50000:
        return out_mp4

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        a1 = tmp / "a1.mp3"
        a2 = tmp / "a2.mp3"
        a_full = tmp / "full.mp3"

        reveal_text = f"Правильный ответ: {q['options'][q['answer']]}. {q['explain']} {spec['voice_cta']}"
        _tts_sync(spec["voice_intro"], a1, ffmpeg_exe)
        _tts_sync(reveal_text, a2, ffmpeg_exe)

        dur1 = max(4.2, _media_duration(ffmpeg_exe, a1) + 1.8)
        dur2 = max(4.5, _media_duration(ffmpeg_exe, a2) + 0.6)

        pause_sec = max(1.2, dur1 - _media_duration(ffmpeg_exe, a1))
        subprocess.run(
            [
                ffmpeg_exe, "-y",
                "-i", str(a1),
                "-f", "lavfi", "-t", f"{pause_sec:.2f}", "-i", "anullsrc=r=24000:cl=mono",
                "-i", str(a2),
                "-filter_complex", "[0:a][1:a][2:a]concat=n=3:v=0:a=1[outa]",
                "-map", "[outa]", "-c:a", "libmp3lame", "-q:a", "3", str(a_full),
            ],
            check=True, capture_output=True,
        )

        p_q3 = tmp / "q3.png"
        p_q2 = tmp / "q2.png"
        p_q1 = tmp / "q1.png"
        p_rev = tmp / "rev.png"
        render_slide(spec, q, "question", 3).save(p_q3)
        render_slide(spec, q, "question", 2).save(p_q2)
        render_slide(spec, q, "question", 1).save(p_q1)
        render_slide(spec, q, "reveal", 0).save(p_rev)

        q_intro_dur = max(1.2, dur1 - 3.0)
        concat_txt = tmp / "slides.txt"
        concat_txt.write_text(
            f"file '{p_q3.as_posix()}'\nduration {q_intro_dur + 1.0:.2f}\n"
            f"file '{p_q2.as_posix()}'\nduration 1.00\n"
            f"file '{p_q1.as_posix()}'\nduration 1.00\n"
            f"file '{p_rev.as_posix()}'\nduration {dur2:.2f}\n"
            f"file '{p_rev.as_posix()}'\n",
            encoding="utf-8",
        )

        subprocess.run(
            [
                ffmpeg_exe, "-y",
                "-f", "concat", "-safe", "0", "-i", str(concat_txt),
                "-i", str(a_full),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "128k",
                "-shortest", "-movflags", "+faststart",
                str(out_mp4),
            ],
            check=True, capture_output=True,
        )
    return out_mp4


def main():
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    specs = build_specs(20)
    captions = []
    schedule = ["# План публикаций на 20 дней (TikTok + YouTube Shorts)\n"]
    for day, spec in enumerate(specs, 1):
        mp4 = build_video(spec, ffmpeg_exe)
        print(f"[{day}/{len(specs)}]", mp4.name, mp4.stat().st_size, "bytes")
        captions.append(
            f"=== День {day}: {mp4.name} ===\n"
            f"Заголовок: {spec['title']}\n"
            f"TikTok:\n{spec['title']}\n1-й урок бесплатно 👉 https://t.me/profpaws_bot?start=tiktok\n{spec['tags']}\n\n"
            f"YouTube Shorts:\n{spec['title']}\n1-й урок бесплатно в Telegram: https://t.me/profpaws_bot?start=youtube\n{spec['tags']}\n"
        )
        schedule.append(f"| День {day} | `{mp4.name}` | {spec['badge']} | {spec['title']} |")

    (OUT_DIR / "captions.txt").write_text("\n".join(captions), encoding="utf-8")
    (OUT_DIR / "schedule_20days.md").write_text(
        schedule[0]
        + "\n| День | Файл | Тема | Заголовок |\n|---|---|---|---|\n"
        + "\n".join(schedule[1:])
        + "\n",
        encoding="utf-8",
    )
    print("Done:", len(specs), "videos ready in", OUT_DIR)


if __name__ == "__main__":
    main()
