# Une ligne du script = un mp3. Ligne optionnelle en tête : "#voice=... rate=+6% pitch=+0Hz"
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
            lines.append(l)
        os.makedirs(f"out/{name}", exist_ok=True)
        for i, t in enumerate(lines, 1):
            await edge_tts.Communicate(t, voice, rate=rate, pitch=pitch).save(f"out/{name}/{i:02d}.mp3")
            print(name, i, t)
asyncio.run(main())
