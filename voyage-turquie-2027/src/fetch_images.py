import json, re, sys, time, urllib.parse, urllib.request, os
sys.path.insert(0, os.path.dirname(__file__))
from data import DAYS
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "TurkeyTravelGuideBuilder/1.0 (https://claude.ai/code; personal one-off use)"}
EXTRA = ["Istanbul skyline Bosphorus", "Sapanca Lake", "Bursa city Uludag view", "Istanbul Galata sunset"]
def slug(q): return re.sub(r"[^a-z0-9]+", "_", q.lower()).strip("_")
def get(url):
    for i in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except Exception as e:
            print("  retry", e); time.sleep(10 * (i + 1))
    return None
qs = EXTRA + [s[4] for d in DAYS for s in d["steps"] if s[4]]
credits = {}
if os.path.exists(f"{OUT}/credits.json"): credits = json.load(open(f"{OUT}/credits.json"))
for q in dict.fromkeys(qs):
    f = f"{OUT}/{slug(q)}.jpg"
    if os.path.exists(f): continue
    api = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrlimit=12"
           "&prop=imageinfo&iiprop=url|size|mime|extmetadata&iiurlwidth=1280&gsrsearch=" + urllib.parse.quote(q + " filetype:bitmap"))
    raw = get(api)
    if not raw: print("FAIL", q); continue
    res = json.loads(raw); pages = sorted(res.get("query", {}).get("pages", {}).values(), key=lambda p: p["index"])
    pick = None
    for p in pages:
        ii = p["imageinfo"][0]
        if ii["mime"] == "image/jpeg" and ii["width"] >= 1400 and not re.search(r"(?i)ceiling|map|plan|LOC_|drawing|engraving|stamp|18[0-9]{2}|19[0-6][0-9]", p["title"]) and 1.2 <= ii["width"] / ii["height"] <= 2.0:
            pick = p; break
    if not pick:
        for p in pages:
            ii = p["imageinfo"][0]
            if ii["mime"] == "image/jpeg" and ii["width"] >= 960 and 1.15 <= ii["width"] / ii["height"] <= 2.1 and not re.search(r"(?i)ceiling|map|plan|LOC_", p["title"]):
                pick = p
                if ii["width"] <= 1280:
                    u = ii["url"]; name = u.rsplit("/", 1)[1]
                    ii["thumburl"] = u.replace("/commons/", "/commons/thumb/") + "/960px-" + name
                break
    if not pick: print("NONE", q); continue
    ii = pick["imageinfo"][0]; time.sleep(6)
    data = get(ii["thumburl"].replace("thumb.wikimedia.org","upload.wikimedia.org").split("?")[0])
    if not data: print("FAIL", q); continue
    open(f, "wb").write(data)
    md = ii.get("extmetadata", {})
    credits[slug(q)] = dict(title=pick["title"], author=re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "?"))[:80],
                            license=md.get("LicenseShortName", {}).get("value", "?"))
    print("OK", q, "->", pick["title"]); time.sleep(8)
    json.dump(credits, open(f"{OUT}/credits.json", "w"), ensure_ascii=False, indent=1)
