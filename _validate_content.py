import content

expected = {"oge": 30, "ege": 30, "eng": 30, "python": 10, "rust": 10, "cpp": 10}
ok = True
for key, want in expected.items():
    d = content.DIRECTIONS.get(key)
    if not d:
        print("MISSING", key); ok = False; continue
    lessons = d["lessons"]
    print(f"{key}: {len(lessons)} lessons (want {want})")
    if len(lessons) != want: ok = False
    ids = [l["id"] for l in lessons]
    if len(ids) != len(set(ids)):
        print("  DUPLICATE ids!"); ok = False
    for l in lessons:
        if not l.get("cards"): print("  no cards:", l["id"]); ok = False
        if not l.get("quiz"): print("  no quiz:", l["id"]); ok = False
        for q in l.get("quiz", []):
            if not (0 <= q.get("answer", -1) < len(q.get("options", []))):
                print("  bad answer:", l["id"], q.get("q")); ok = False
            if len(q.get("options", [])) < 2:
                print("  few options:", l["id"]); ok = False
        if key in ("python", "rust", "cpp"):
            if not l.get("code"): print("  no code tasks:", l["id"]); ok = False
            for t in l.get("code", []):
                if "expected_output" not in t: print("  no expected:", l["id"]); ok = False
                if "starter" not in t: print("  no starter:", l["id"]); ok = False

print("\nRESULT:", "OK" if ok else "PROBLEMS")
raise SystemExit(0 if ok else 1)
