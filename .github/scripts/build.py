import json
import os
import re
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from xml.sax.saxutils import escape

SITE = "https://mmvohid.github.io/"
POST_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}-[\w.-]+\.md$")


def write(path, text):
    with open(path, "w", encoding="utf-8") as output:
        output.write(text)


def title(name):
    with open(os.path.join("posts", name), encoding="utf-8") as post:
        match = re.search(r"^#\s+(.+)$", post.read(), re.MULTILINE)
    return match.group(1).strip() if match else name[11:-3].replace("-", " ")


names = sorted(
    name for name in os.listdir("posts")
    if POST_PATTERN.match(name) and os.path.isfile(os.path.join("posts", name))
)

write("posts/index.json", json.dumps(names, ensure_ascii=False, indent=2) + "\n")

items = ""
urls = f"  <url><loc>{escape(SITE)}</loc></url>\n  <url><loc>{escape(SITE)}blog.html</loc></url>\n  <url><loc>{escape(SITE)}projects.html</loc></url>\n"
for name in reversed(names):
    link = f"{SITE}post.html?file={name}"
    date = datetime.strptime(name[:10], "%Y-%m-%d").replace(
        tzinfo=timezone(timedelta(hours=5))
    )
    items += (
        "    <item>\n"
        f"      <title>{escape(title(name))}</title>\n"
        f"      <link>{escape(link)}</link>\n"
        f"      <guid>{escape(link)}</guid>\n"
        f"      <pubDate>{format_datetime(date)}</pubDate>\n"
        "    </item>\n"
    )
    urls += (
        f"  <url><loc>{escape(link)}</loc>"
        f"<lastmod>{name[:10]}</lastmod></url>\n"
    )

write(
    "feed.xml",
    f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>mmVohid — Backend qaydlar</title>
    <link>{escape(SITE)}</link>
    <description>Backend va muhandislik qaydlari.</description>
    <language>uz</language>
{items}  </channel>
</rss>
""",
)
write(
    "sitemap.xml",
    f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}</urlset>
""",
)
