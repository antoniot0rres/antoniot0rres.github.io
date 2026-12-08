"""Copy the links of the Linktree page into links.json, with the thumbnails inside it.

Run from the repository root. The Linktree address comes from CONFIG in index.html.
"""
import base64
import json
import re
import subprocess
import sys
from pathlib import Path

MAX_THUMB = 50_000


def get(url):
    # Linktree answers 403 to Python on GitHub's servers, but accepts plain curl.
    out = subprocess.run(
        ["curl", "-gsSL", "--fail", "--max-time", "20", "-w", "\n%{content_type}", "--url", url],
        stdout=subprocess.PIPE, check=True).stdout
    body, kind = out.rsplit(b"\n", 1)
    return body, kind.decode().split(";")[0]


def thumbnail(item):
    """Linktree's own 100px version, cropped as set there, as a data URI."""
    url = item["thumbnail"]
    crop = ((item.get("modifiers") or {}).get("thumbnailAttributes") or {}).get("crop")
    crop = crop or {"x": 0, "y": 0, "width": 1, "height": 1}
    # Without a crop Linktree returns a square cut from the middle.
    area = "{width:.4f},{height:.4f},x{left:.2f}p,y{top:.2f}p,safe".format(
        left=crop["x"] * 100, top=crop["y"] * 100, **crop)
    data, kind = get(f"{url}?io=true&size=thumbnail-stack_v1_0&crop={area}")
    if not kind.startswith("image/") or len(data) > MAX_THUMB:
        print(f"no thumbnail ({kind}, {len(data)} bytes): {url}")
        return None
    return f"data:{kind};base64,{base64.b64encode(data).decode()}"


def usable(item):
    url = item.get("url") or ""
    if url.rstrip("/") == own_site:
        return False
    if not url.startswith(("https://", "http://")):
        print(f"skipped, no web address: {item.get('type')} {item.get('title')}")
        return False
    return True


own_site = "https://" + Path("CNAME").read_text().strip()
page = re.search(r'url: *"(https://linktr\.ee/[^"]+)"', Path("index.html").read_text("utf-8"))[1]
html = get(page)[0].decode("utf-8")
data = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
if not data:
    sys.exit("Linktree changed its page format: links.json was left as it was")
props = json.loads(data[1])["props"]["pageProps"]

links = []
for item in filter(usable, props["links"]):
    link = {"title": item.get("title") or item["url"], "url": item["url"]}
    if item.get("thumbnail") and (thumb := thumbnail(item)):
        link["thumb"] = thumb
    links.append(link)
if not links:
    sys.exit("Found no links on the Linktree page: links.json was left as it was")
social = [{"type": s["type"], "url": s["url"]} for s in filter(usable, props["socialLinks"])]

text = json.dumps({"links": links, "social": social}, ensure_ascii=False, indent=2) + "\n"
Path("links.json").write_text(text, "utf-8", newline="\n")
print(f"links.json: {len(links)} links, {len(social)} social")
