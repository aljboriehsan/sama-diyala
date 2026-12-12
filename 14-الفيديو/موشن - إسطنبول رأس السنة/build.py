"""موشن "رأس السنة في إسطنبول" (ريل 1080x1920، 30 إطاراً، 25.9 ث، التصميم الأبيض).
1- يقص لقطات متصلة من مقاطع إسطنبول (14-الفيديو/مقاطع/إسطنبول/) على إيقاع bfcmusic-christmas-party-time
   (الضربة 0.4291 ث، تبدأ من 58.533 لتنتهي مع ختام المقطوعة الطبيعي، والقطع كل 4 أو 8 ضربات).
2- يركّب فوقها طبقة النصوص والرسوم المتحركة (نصوص.html، تُرسم إطاراً بإطار بـ render_anim.js).
3- يضيف الموسيقى بتلاشٍ في النهاية ويسوّي العلو إلى -14 LUFS.
الاستخدام: python3 build.py [--skip-text]
"""
import subprocess, os, sys, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', 'مقاطع', 'إسطنبول')
SRC = {'yacht': 'إسطنبول - ألعاب نارية ويخت على البوسفور - معتدل.mp4',
       'bridge': 'إسطنبول - ألعاب نارية وجسر 15 تموز الأحمر من الأعلى - شتوي.mp4',
       'beyo': 'إسطنبول - أضواء رأس السنة في بيوغلو وتقسيم وغلطة - شتوي.mp4',
       'tram': 'إسطنبول - ليل ممطر الترام وغلطة وأورتاكوي - شتوي.mp4',
       'tree': 'إسطنبول - شجرة رأس السنة وأضواء الأسواق - شتوي.mp4'}
MUSIC = os.path.join(HERE, '..', 'موسيقى', 'bfcmusic-christmas-party-time-249613.mp3')
B = 0.4291; M0 = 59.391 - 2 * B; TOTAL = round(84.391 - M0, 3); W, H, FPS = 1080, 1920, 30
# (from beat, to beat or None=end, source, start in source) — every piece sits inside one continuous source shot
SEGS = [(0, 8, 'yacht', 0.2),                                        # الهوك
        (8, 16, 'bridge', 2.0),                                       # المسار
        (16, 20, 'beyo', 2.0), (20, 24, 'tram', 0.5), (24, 28, 'tree', 5.0), (28, 32, 'yacht', 5.5),  # إسطنبول
        (32, 48, 'bridge', 21.5),                                     # العرض والمدد
        (48, None, 'bridge', 36.0)]                                   # الختام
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
out = os.path.join(HERE, 'إسطنبول رأس السنة.mp4')
fade = TOTAL - 1.5
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-framerate', str(FPS), '-i', os.path.join(frames, '%04d.png'),
                '-ss', f'{M0:.3f}', '-t', str(TOTAL), '-i', MUSIC,
                '-filter_complex', f"[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
                                   f"[2:a]afade=t=out:st={fade}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(TOTAL), out], check=True)
print('saved', out)
