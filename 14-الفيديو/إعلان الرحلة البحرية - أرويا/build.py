"""إعلان الرحلة البحرية على أرويا (ريل 1080x1920، 30 إطاراً).
1- يقص اللقطات على إيقاع موسيقى jonasblakewood-travel (تبدأ من 17.16 ث، الضربة ~0.535 ث):
   لقطات البطل 4–6 ضربات، ومونتاج مرافق السفينة ضربة واحدة لكل لقطة (لقطات المصدر نصف ثانية).
2- يركّب فوقها طبقة النصوص المتحركة (عناصر/نصوص.html، تُرسم إطاراً بإطار بـ render_anim.js).
3- يضيف الموسيقى بتلاشٍ في النهاية ويسوّي العلو إلى -14 LUFS.
الاستخدام: python3 build.py [--skip-text]
"""
import subprocess, os, sys, hashlib, json
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, '..', 'مقاطع', 'رحلة بحرية - أرويا')
SRC = {
    'bow':   'أرويا - مقدمة السفينة والغروب ولقطة علوية (حساب أرويا).mov',
    'night': 'أرويا - السفينة ليلاً في الميناء (Murat Şeker).mp4',
    'inside':'أرويا - مرافق السفينة من الداخل، لقطات نصف ثانية (Meshari Fahad).mp4',
    'kusa':  'كوشاداسي - المدينة والخليج وسفينة راسية (Mehmet Elçi).mp4',
    'wake':  'أثر السفينة على الماء عند الغروب (Seraj Basaheeh).mp4',
}
MUSIC = os.path.join(HERE, '..', 'موسيقى', 'jonasblakewood-travel-travel-music-580608.mp3')
M0 = 17.16
BEATS = [17.16,17.72,18.25,18.74,19.23,19.71,20.25,20.81,21.34,21.87,22.43,22.96,23.52,24.06,24.59,25.08,25.54,26.08,
         26.61,27.17,27.70,28.26,28.82,29.33,29.88,30.37,30.86,31.35,31.88,32.44,33.00,33.53,34.06,34.62,35.16,35.71,
         36.25,36.80,37.36,37.89,38.43,38.99,39.52]
T = [round(b - M0, 3) for b in BEATS]
TOTAL = 29.4
W, H, FPS = 1080, 1920, 30

# (from beat index, to beat index or None=end, source, start, end-of-source-shot or None)
MONT = [22.67, 5.17, 6.17, 7.17, 19.17, 11.17, 26.67, 24.17, 25.17, 16.17, 13.67, 18.17, 28.17, 17.17]
SEGS = [(0, 6, 'bow', 5.6, None), (6, 10, 'night', 0.5, None), (10, 14, 'kusa', 0.3, None)]
for i, s in enumerate(MONT):
    SEGS.append((14 + i, 15 + i, 'inside', s + 0.03, s + 0.47))
SEGS += [(28, 32, 'bow', 21.9, None), (32, 36, 'wake', 0.5, None), (36, 40, 'kusa', 21.3, None), (40, None, 'bow', 28.2, None)]

cache = os.path.join(HERE, '.cache'); os.makedirs(cache, exist_ok=True)
parts = []
for a, b, key, st, en in SEGS:
    t0 = T[a]; t1 = T[b] if b is not None else TOTAL
    n = int(round(t1 * FPS)) - int(round(t0 * FPS))
    dur = n / FPS
    src = os.path.join(LIB, SRC[key])
    if en is not None:                       # short source shot: stretch to fill the beat (no cut inside)
        sp = (en - st) / dur
        pre = f"setpts=(PTS-STARTPTS)/{sp:.4f}," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1," if sp < 0.95 else "")
        win = en - st
    else:
        pre, win = "", dur
    z = 0.06 if key == 'inside' else 0.04
    vf = (f"{pre}fps={FPS},scale={2*W}:{2*H}:flags=lanczos,setsar=1,"
          f"zoompan=z='1+{z}*on/{n}':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
          f"trim=end_frame={n},setpts=PTS-STARTPTS,eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.35,format=yuv420p")
    tag = hashlib.md5(f'{key}|{st}|{win}|{n}|{vf}'.encode()).hexdigest()[:10]
    out = os.path.join(cache, f'seg_{a:02d}_{tag}.mp4')
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(st), '-t', str(win + 0.3), '-i', src, '-an', '-vf', vf,
                        '-frames:v', str(n), '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', out], check=True)
    parts.append(out)
lst = os.path.join(cache, 'list.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
base = os.path.join(cache, 'base.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
json.dump({'beats': T, 'total': TOTAL}, open(os.path.join(HERE, 'عناصر', 'توقيت.json'), 'w'))

frames = os.path.join(cache, 'text')
if '--skip-text' not in sys.argv:
    subprocess.run(['rm', '-rf', frames]); 
    subprocess.run(['node', os.path.join(HERE, '..', '..', '07-أدوات', 'فيديو', 'render_anim.js'),
                    os.path.join(HERE, 'عناصر', 'نصوص.html'), frames, str(TOTAL), str(FPS)], check=True)
out = os.path.join(HERE, 'إعلان الرحلة البحرية - أرويا.mp4')
fade = TOTAL - 1.6
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-framerate', str(FPS), '-i', os.path.join(frames, '%04d.png'),
                '-ss', str(M0), '-t', str(TOTAL), '-i', MUSIC,
                '-filter_complex', f"[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v];"
                                   f"[2:a]afade=t=out:st={fade}:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', str(TOTAL), out], check=True)
print('saved', out)
