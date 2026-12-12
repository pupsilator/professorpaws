"""Export lesson content to a JS file for offline Mini App mode."""
import json
import content

data = {
    "DIRECTIONS": content.DIRECTIONS,
    "FREE_LESSONS": content.FREE_LESSONS,
    "PLANS": content.PLANS,
}

js = "window.PP_CONTENT = " + json.dumps(data, ensure_ascii=False) + ";\n"
with open("webapp/content.local.js", "w", encoding="utf-8") as f:
    f.write(js)
print("webapp/content.local.js written,", len(js), "chars")
