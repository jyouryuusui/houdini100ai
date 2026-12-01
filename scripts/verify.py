from pathlib import Path
from bs4 import BeautifulSoup as B
from urllib.parse import urlsplit
from PIL import Image
import re,json
p=Path("docs"); errors=[]; pages=list(p.rglob("*.html"))
for f in pages:
 s=B(f.read_text(encoding="utf8"),"html.parser")
 for t in s.select("[href],[src]"):
  u=t.get("href",t.get("src")); q=urlsplit(u)
  if q.scheme or not q.path: continue
  if q.path.startswith(("/", "\\")):errors.append((str(f),u,"absolute"))
  d=(f.parent/q.path).resolve()
  if d.is_dir():d=d/"index.html"
  if not d.is_file():errors.append((str(f),u,"missing"))
 for t in s.select("img"):
  if not t.get("alt"):errors.append((str(f),"missing alt"))
 if re.search(r"[A-Z]:\\\\|file://|data:image",f.read_text(encoding="utf8")):errors.append((str(f),"private/embedded"))
assert len(pages)==110,len(pages)
for route in ["gallery","migration","intent","initial","evolution","hip","direction"]:
 s=B((p/route/"index.html").read_text(encoding="utf8"),"html.parser")
 assert len(s.select("[data-search]"))==100
for f in p.rglob("*.webp"):
 with Image.open(f) as im: im.verify()
print("pages",len(pages),"images",len(list(p.rglob("*.webp"))),"errors",errors,"total bytes",sum(f.stat().st_size for f in p.rglob("*") if f.is_file()))
assert not errors



