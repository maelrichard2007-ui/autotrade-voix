# Une ligne du script = un mp3. Réglages globaux : "#voice=... rate=+6% pitch=+0Hz" ; par ligne : "[rate=+2% pitch=+3Hz] texte"
import asyncio, glob, os, edge_tts
async def main():
    for f in sorted(glob.glob("scripts/*.txt")):
        name = os.path.splitext(os.path.basename(f))[0]
        voice, rate, pitch = "fr-FR-RemyMultilingualNeural", "+6%", "+0Hz"
        lines = []
        for l in open(f, encoding="utf-8"):
            l = l.strip()
            if not l: continue
            if l.startswith("#"):
                for kv in l[1:].split():
                    k, _, v = kv.partition("=")
                    if k == "voice": voice = v
                    if k == "rate": rate = v
                    if k == "pitch": pitch = v
                continue
            o = {}
            if l.startswith("["):
                head, _, l = l[1:].partition("]")
                o = dict(kv.partition("=")[::2] for kv in head.split())
                l = l.strip()
            lines.append((l, o))
        os.makedirs(f"out/{name}", exist_ok=True)
        for i, (t, o) in enumerate(lines, 1):
            await edge_tts.Communicate(t, o.get("voice", voice), rate=o.get("rate", rate), pitch=o.get("pitch", pitch)).save(f"out/{name}/{i:02d}.mp3")
            print(name, i, t)
asyncio.run(main())
