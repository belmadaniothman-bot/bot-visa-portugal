# -*- coding: utf-8 -*-
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import DAYS, HOTELS, CONSEILS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "img")
CREDITS = json.load(open(os.path.join(IMG, "credits.json"))) if os.path.exists(os.path.join(IMG, "credits.json")) else {}
e = html.escape


def slug(q):
    return re.sub(r"[^a-z0-9]+", "_", q.lower()).strip("_")


def img(q, cls="ph"):
    if q and os.path.exists(f"{IMG}/{slug(q)}.jpg"):
        return f'<div class="{cls}" style="background-image:url(\'file://{ROOT}/build/img_small/{slug(q)}.jpg\')"></div>'
    return ""


CITY_COLOR = {"Istanbul": "#b3261e", "Sapanca": "#1b7a5a", "Bursa": "#1f5fa8"}

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'DejaVu Sans', Arial, sans-serif; color: #1d1d1f; font-size: 10.5pt; }
.page { width: 210mm; min-height: 297mm; padding: 11mm 13mm 12mm; page-break-after: always; position: relative; }
.cover { padding: 0; height: 297mm; color: #fff; background: #111 center/cover; display: flex; flex-direction: column; justify-content: flex-end; }
.cover .shade { background: linear-gradient(transparent, rgba(0,0,0,.85) 45%); padding: 30mm 16mm 18mm; }
.cover h1 { font-size: 34pt; margin: 0 0 4mm; line-height: 1.1; }
.cover p { font-size: 13pt; margin: 2mm 0; opacity: .95; }
.route { display: flex; gap: 3mm; margin-top: 8mm; }
.route div { flex: 1; border-radius: 3mm; padding: 3mm; font-size: 10pt; }
h2 { font-size: 19pt; margin: 0 0 4mm; color: #b3261e; }
h3 { margin: 6mm 0 2mm; font-size: 13pt; }
table { width: 100%; border-collapse: collapse; font-size: 9.5pt; }
th, td { text-align: left; padding: 1.5mm 2mm; border-bottom: 1px solid #ddd; vertical-align: top; }
th { background: #f3efe9; }
.dayhead { display: flex; align-items: stretch; border-radius: 3mm; overflow: hidden; margin-bottom: 4mm; color: #fff; }
.dayhead .num { padding: 4mm 5mm; font-size: 24pt; font-weight: bold; background: rgba(0,0,0,.18); display: flex; align-items: center; }
.dayhead .t { padding: 3mm 5mm; }
.dayhead .t .d { font-size: 10pt; text-transform: uppercase; letter-spacing: .5px; opacity: .9; }
.dayhead .t .h { font-size: 14.5pt; font-weight: bold; margin-top: 1mm; }
.intro { background: #fff7e6; border-left: 4px solid #e6a100; padding: 2.5mm 4mm; margin-bottom: 4mm; font-size: 10pt; }
.step { display: flex; gap: 4mm; margin-bottom: 2.6mm; page-break-inside: avoid; }
.step .ph { width: 50mm; min-width: 50mm; height: 33mm; border-radius: 2.5mm; background: #ddd center/cover; }
.step .time { font-weight: bold; color: #fff; border-radius: 2mm; padding: 0.6mm 2mm; font-size: 9pt; display: inline-block; margin-right: 2mm; }
.step .name { font-weight: bold; font-size: 11.5pt; }
.step .desc { margin: 1.2mm 0; line-height: 1.32; font-size: 9.4pt; }
.step .info { font-size: 8.8pt; color: #444; background: #f4f4f6; border-radius: 2mm; padding: 1.4mm 2.5mm; line-height: 1.35; }
.step > div:last-child { flex: 1; }
.hotel { font-size: 9pt; color: #555; margin-bottom: 3mm; }
.tip { margin-bottom: 3.5mm; page-break-inside: avoid; }
.tip b { color: #b3261e; }
.credits { font-size: 5.6pt; color: #666; line-height: 1.25; columns: 3; }
.footer { position: absolute; bottom: 6mm; left: 14mm; right: 14mm; font-size: 8pt; color: #999; display: flex; justify-content: space-between; }
"""


def build():
    out = [f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    hero = f"file://{IMG}/{slug('Istanbul skyline Bosphorus')}.jpg"
    out.append(f"""<div class="page cover" style="background-image:url('{hero}')"><div class="shade">
      <p style="letter-spacing:3px;text-transform:uppercase;font-size:11pt">Guide de voyage personnel</p>
      <h1>Turquie 2027<br>Istanbul · Sapanca · Bursa</h1>
      <p>Du lundi 26 juillet au jeudi 12 août 2027 — 18 jours, 17 nuits</p>
      <p>Programme détaillé jour par jour, horaires, jours de fermeture et photos des lieux</p>
      <div class="route">
        <div style="background:#b3261e">🕌 Istanbul<br><b>26 juil → 2 août</b><br>Aven Hotel · 7 nuits</div>
        <div style="background:#1b7a5a">🌲 Sapanca<br><b>2 → 4 août</b><br>Best Western Plus · 2 nuits</div>
        <div style="background:#1f5fa8">⛰️ Bursa<br><b>4 → 8 août</b><br>Kayhan City · 4 nuits</div>
        <div style="background:#b3261e">🌉 Istanbul<br><b>8 → 12 août</b><br>Inntel Taksim · 4 nuits</div>
      </div></div></div>""")

    # Page récap
    out.append('<div class="page"><h2>Vos hôtels</h2><table><tr><th>Ville</th><th>Hôtel</th><th>Arrivée</th><th>Départ</th><th>Nuits</th></tr>')
    for h in HOTELS:
        out.append(f"<tr><td><b>{e(h['ville'])}</b></td><td>{e(h['nom'])}<br><small>{e(h['adresse'])}<br>☎ {e(h['tel'])}</small></td>"
                   f"<td>{e(h['arrivee'])}</td><td>{e(h['depart'])}</td><td>{h['nuits']}</td></tr>")
    out.append("</table><h3>Le programme en un coup d'œil</h3><table><tr><th>Jour</th><th>Date</th><th>Ville</th><th>Programme</th></tr>")
    for d in DAYS:
        out.append(f"<tr><td>J{d['n']}</td><td>{e(d['date'])}</td><td style='color:{CITY_COLOR[d['ville']]}'><b>{d['ville']}</b></td><td>{e(d['titre'])}</td></tr>")
    out.append("</table><div class='footer'><span>Turquie 2027</span><span>Récapitulatif</span></div></div>")

    for d in DAYS:
        c = CITY_COLOR[d["ville"]]
        out.append(f"""<div class="page"><div class="dayhead" style="background:{c}"><div class="num">J{d['n']}</div>
           <div class="t"><div class="d">{e(d['date'])} 2027 · {d['ville']}</div><div class="h">{e(d['titre'])}</div></div></div>
           <div class="hotel">🛏️ Nuit : {e(d['hotel'])}</div><div class="intro">{e(d['intro'])}</div>""")
        for t, name, desc, info, q in d["steps"]:
            ph = img(q)
            info_html = f'<div class="info">ℹ️ {e(info)}</div>' if info else ""
            out.append(f"""<div class="step{'' if ph else ' noimg'}">{ph}<div><span class="time" style="background:{c}">{e(t)}</span>
               <span class="name">{e(name)}</span><div class="desc">{e(desc)}</div>{info_html}</div></div>""")
        out.append(f"<div class='footer'><span>Turquie 2027 · {d['ville']}</span><span>Jour {d['n']} / 18</span></div></div>")

    out.append('<div class="page"><h2>Conseils pratiques</h2>')
    for t, txt in CONSEILS:
        out.append(f'<div class="tip"><b>{e(t)}</b><br>{e(txt)}</div>')
    out.append("<h3>Crédits photos (Wikimedia Commons)</h3><div class='credits'>")
    for k, v in CREDITS.items():
        out.append(f"{e(v['title'].replace('File:', ''))} — {e(v['author'])} ({e(v['license'])})<br>")
    out.append("</div><p style='font-size:8pt;color:#777;margin-top:4mm'>Horaires relevés fin 2026 dans des sources publiques ; ils peuvent changer. "
               "Vérifiez la veille sur les sites officiels.</p></div></body></html>")
    return "\n".join(out)


if __name__ == "__main__":
    import json, subprocess
    html_path = os.path.join(ROOT, "build", "guide.html")
    os.makedirs(os.path.dirname(html_path), exist_ok=True)
    open(html_path, "w").write(build())
    jp = os.path.join(ROOT, "build", "pdfjob.json")
    json.dump([dict(type="pdf", html=html_path, out=os.path.abspath(sys.argv[1]))], open(jp, "w"))
    subprocess.run(["node", os.path.join(ROOT, "src", "render.js"), jp], check=True,
                   env=dict(os.environ, NODE_PATH="/opt/node22/lib/node_modules"))
    print("PDF ->", sys.argv[1])
