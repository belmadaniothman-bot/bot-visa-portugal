# -*- coding: utf-8 -*-
"""Vidéo guide : narration française (edge-tts) + diaporama animé des lieux."""
import asyncio, html, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import edge_tts
from data import DAYS
import narration as N
from build_pdf import slug, IMG, ROOT, CITY_COLOR

B = os.path.join(ROOT, "build", "video"); os.makedirs(B, exist_ok=True)
VOICE = "fr-FR-HenriNeural"
e = html.escape


async def tts(text, out):
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return
    for i in range(4):
        try:
            await edge_tts.Communicate(text, VOICE, rate="+4%", proxy=os.environ.get("HTTPS_PROXY")).save(out)
            return
        except Exception as ex:
            print("tts retry", ex); await asyncio.sleep(5)
    raise RuntimeError("tts")


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


FONT = "font-family:'DejaVu Sans',sans-serif;"


def title_html(bg_color, big, small, sub, photo=None):
    bg = f"background:linear-gradient(rgba(0,0,0,.35),rgba(0,0,0,.75)),url('file://{photo}') center/cover;" if photo else f"background:{bg_color};"
    return f"""<html><body style="margin:0;width:1920px;height:1080px;{bg}{FONT}color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 140px;box-sizing:border-box">
    <div style="font-size:40px;letter-spacing:6px;text-transform:uppercase;opacity:.9">{e(small)}</div>
    <div style="font-size:92px;font-weight:bold;line-height:1.08;margin:24px 0">{big}</div>
    <div style="font-size:40px;opacity:.95;border-left:10px solid {bg_color};padding-left:28px">{e(sub)}</div></body></html>"""


def caption_html(color, daylabel, time, name):
    return f"""<html><body style="margin:0;width:1920px;height:1080px;background:transparent;{FONT}">
    <div style="position:absolute;top:50px;left:60px;background:{color};color:#fff;font-size:34px;padding:12px 26px;border-radius:12px;font-weight:bold">{e(daylabel)}</div>
    <div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(transparent,rgba(0,0,0,.85))"></div>
    <div style="position:absolute;left:60px;bottom:60px;color:#fff">
      <span style="background:{color};font-size:36px;padding:6px 18px;border-radius:10px;font-weight:bold">{e(time)}</span>
      <div style="font-size:70px;font-weight:bold;margin-top:14px;text-shadow:0 3px 12px #000">{e(name)}</div></div></body></html>"""


def build_segments():
    segs = []  # (key, text, slides[(type, html, photo)])
    hero = f"{IMG}/{slug('Istanbul skyline Bosphorus')}.jpg"
    segs.append(("00_intro", N.INTRO, [("title", title_html("#b3261e", "Turquie 2027", "Votre guide de voyage",
                 "Istanbul · Sapanca · Bursa — 26 juillet → 12 août", hero), None)] +
                 [("photo", caption_html(col, "Votre itinéraire", dates, city), f"{IMG}/{slug(q)}.jpg")
                  for col, dates, city, q in [("#b3261e", "26 juil → 2 août", "Istanbul", "Istanbul Galata sunset"),
                                              ("#1b7a5a", "2 → 4 août", "Sapanca", "Sapanca Lake"),
                                              ("#1f5fa8", "4 → 8 août", "Bursa", "Bursa city Uludag view")]]))
    for d in DAYS:
        c = CITY_COLOR[d["ville"]]
        shots = [s for s in d["steps"] if s[4] and os.path.exists(f"{IMG}/{slug(s[4])}.jpg")]
        first = f"{IMG}/{slug(shots[0][4])}.jpg" if shots else None
        slides = [("title", title_html(c, f"Jour {d['n']}", f"{d['date']} 2027 · {d['ville']}", d["titre"], first), None)]
        for t, name, *_rest in shots:
            q = _rest[2]
            slides.append(("photo", caption_html(c, f"J{d['n']} · {d['date']}", t, name), f"{IMG}/{slug(q)}.jpg"))
        segs.append((f"{d['n']:02d}_day", N.DAYS[d["n"]], slides))
    segs.append(("99_outro", N.OUTRO, [("title", title_html("#b3261e", "Bon voyage !",
                 "À retenir", "Topkapı : mardi · Musées & palais : lundi · Grand Bazar : dimanche · Mosquées : vendredi midi",
                 f"{IMG}/{slug('Istanbul Galata sunset')}.jpg"), None)]))
    return segs


def main():
    import json
    segs = build_segments()
    async def all_tts():
        for k, t, _ in segs:
            await tts(t, f"{B}/{k}.mp3")
    asyncio.run(all_tts())
    jobs = []
    for k, _, slides in segs:
        for i, (typ, h, _photo) in enumerate(slides):
            hp = f"{B}/{k}_{i}.html"; open(hp, "w").write(h)
            jobs.append(dict(type="png", html=hp, out=f"{B}/{k}_{i}.png", transparent=(typ == "photo")))
    json.dump(jobs, open(f"{B}/jobs.json", "w"))
    subprocess.run(["node", os.path.join(ROOT, "src", "render.js"), f"{B}/jobs.json"], check=True,
                   env=dict(os.environ, NODE_PATH="/opt/node22/lib/node_modules"))
    parts = []
    for k, _, slides in segs:
        a = f"{B}/{k}.mp3"; total = dur(a) + 1.2
        d = total / len(slides)
        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        filt = []
        n_in = 0
        for i, (typ, _h, photo) in enumerate(slides):
            png = f"{B}/{k}_{i}.png"
            # Ken Burns léger : zoom progressif 1.00 -> 1.08
            frames = int(d * 25) + 1
            zoom = f"scale=2880:1620,zoompan=z='1+0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=25,setsar=1"
            if typ == "photo":
                cmd += ["-loop", "1", "-framerate", "25", "-t", f"{d:.3f}", "-i", photo,
                        "-loop", "1", "-framerate", "25", "-t", f"{d:.3f}", "-i", png]
                filt.append(f"[{n_in}:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,{zoom}[b{i}];"
                            f"[b{i}][{n_in+1}:v]overlay=0:0,format=yuv420p,fps=25[v{i}]")
                n_in += 2
            else:
                cmd += ["-loop", "1", "-framerate", "25", "-t", f"{d:.3f}", "-i", png]
                filt.append(f"[{n_in}:v]{zoom},format=yuv420p,fps=25[v{i}]")
                n_in += 1
        cmd += ["-i", a]
        fc = ";".join(filt) + ";" + "".join(f"[v{i}]" for i in range(len(slides))) + f"concat=n={len(slides)}:v=1:a=0,fade=t=in:d=0.4,fade=t=out:st={total-0.4:.3f}:d=0.4[v]"
        fc += f";[{n_in}:a]apad=pad_dur=1.2,atrim=0:{total:.3f}[a]"
        out = f"{B}/{k}.mp4"
        cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
                "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-t", f"{total:.3f}", out]
        subprocess.run(cmd, check=True)
        parts.append(out); print("segment", k, f"{total:.1f}s", flush=True)
    lst = f"{B}/list.txt"; open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    "-movflags", "+faststart", sys.argv[1]], check=True)
    print("VIDEO ->", sys.argv[1], f"{dur(sys.argv[1]):.0f}s")


if __name__ == "__main__":
    main()
