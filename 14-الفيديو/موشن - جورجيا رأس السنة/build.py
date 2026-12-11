"""موشن "رأس السنة في جورجيا" (ريل 1080x1920، 30 إطاراً، 25.9 ث).
1- يقص لقطات متصلة من مقطعي تبليسي وباتومي (14-الفيديو/مقاطع/جورجيا/) على إيقاع bfcmusic-christmas-party-time
   (الضربة 0.4291 ث، تبدأ من 58.533 لتنتهي مع ختام المقطوعة الطبيعي، والقطع كل 4 أو 8 ضربات).
2- يركّب فوقها طبقة النصوص والرسوم المتحركة (نصوص.html، تُرسم إطاراً بإطار بـ render_anim.js).
3- يضيف الموسيقى بتلاشٍ في النهاية ويسوّي العلو إلى -14 LUFS.
الاستخدام: python3 build.py [--skip-text]
"""
import subprocess, os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', 'مقاطع', 'جورجيا')
SRC = {'tbs': 'تبليسي - Kareni Kazarovi.mov', 'bus': 'باتومي - Leading Luxury Lifestyle Platform in Batumi.mov'}
MUSIC = os.path.join(HERE, '..', 'موسيقى', 'bfcmusic-christmas-party-time-249613.mp3')
B = 0.4291; M0 = 59.391 - 2 * B; TOTAL = 25.858; W, H, FPS = 1080, 1920, 30
# (from beat, to beat or None=end, source, start in source) — every piece sits inside one continuous source shot
SEGS = [(0, 8, 'tbs', 0.2), (8, 16, 'tbs', 8.1), (16, 28, 'tbs', 18.0), (28, 32, 'bus', 13.4),
        (32, 36, 'bus', 24.15), (36, 40, 'bus', 32.6), (40, 48, 'bus', 8.85), (48, None, 'tbs', 24.0)]
cache = os.path.join(HERE, '.cache'); os.makedirs(cache, exist_ok=True)
parts = []
for a, b, key, st in SEGS:
    t0 = a * B; t1 = b * B if b is not None else TOTAL
    n = int(round(t1 * FPS)) - int(round(t0 * FPS))
    vf = (f"fps={FPS},scale={2*W}:{2*H}:flags=lanczos,setsar=1,"
          f"zoompan=z='1.02+0.05*on/{n}':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
          f"trim=end_frame={n},setpts=PTS-STARTPTS,eq=contrast=1.04:saturation=1.08,unsharp=5:5:0.3,format=yuv420p")
    tag = hashlib.md5(f'{key}|{st}|{n}|{vf}'.encode()).hexdigest()[:10]
    out = os.path.join(cache, f'seg_{a:02d}_{tag}.mp4')
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(st), '-t', str(n / FPS + 0.3), '-i', os.path.join(LIB, SRC[key]),
                        '-an', '-vf', vf, '-frames:v', str(n), '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', out], check=True)
    parts.append(out)
lst = os.path.join(cache, 'list.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
base = os.path.join(cache, 'base.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
frames = os.path.join(cache, 'text')
if '--skip-text' not in sys.argv:
    subprocess.run(['rm', '-rf', frames])
    subprocess.run(['node', os.path.join(HERE, '..', '..', '07-أدوات', 'فيديو', 'render_anim.js'),
                    os.path.join(HERE, 'نصوص.html'), frames, str(TOTAL), str(FPS)], check=True)
out = os.path.join(HERE, 'جورجيا رأس السنة.mp4')
fade = TOTAL - 1.5
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-framerate', str(FPS), '-i', os.path.join(frames, '%04d.png'),
                '-ss', f'{M0:.3f}', '-t', str(TOTAL), '-i', MUSIC,
                '-filter_complex', f"[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
                                   f"[2:a]afade=t=out:st={fade}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(TOTAL), out], check=True)
print('saved', out)
