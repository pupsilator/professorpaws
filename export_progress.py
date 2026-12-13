"""Export the client progress dashboard to a standalone HTML file."""
import dashboard

path = "progress.html"
with open(path, "w", encoding="utf-8") as f:
    f.write(dashboard.render_html())
print("saved", path)
