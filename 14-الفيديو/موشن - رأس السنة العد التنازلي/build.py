"""موشن "رأس السنة 2027، بقي N يوماً" (ريل 1080x1920، 22.4 ث) من بوست العد التنازلي (09-التصاميم/رأس السنة - العد التنازلي).
يرسم موشن.html إطاراً بإطار (window.seek) ثم يركّبه مع موسيقى bfcmusic-christmas-party-time
(الضربة 0.4291 ث، من 61.966 حتى ختام المقطوعة الطبيعي 84.391).
الاستخدام: DAYS=14 python3 build.py   (الافتراضي 15، عدد الأيام يوم النشر)."""
import subprocess, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DAYS = int(os.environ.get('DAYS', '15'))
src = os.path.join(HERE, 'موشن.html'); s = open(src).read()
s = re.sub(r'const DAYS=\d+;', f'const DAYS={DAYS};', s); open(src, 'w').write(s)
B = 0.4291; M0 = 61.966; TOTAL = round(84.391 - M0, 3); FPS = 30
MUSIC = os.path.join(HERE, '..', 'موسيقى', 'bfcmusic-christmas-party-time-249613.mp3')
fr = os.path.join(HERE, '.cache', 'frames'); subprocess.run(['rm', '-rf', fr])
subprocess.run(['node', os.path.join(HERE, '..', '..', '07-أدوات', 'فيديو', 'render_anim.js'), src, fr, f'{TOTAL:.3f}', str(FPS)], check=True)
out = os.path.join(HERE, f'رأس السنة - بقي {DAYS} يوماً.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fr, '%04d.png'), '-ss', f'{M0:.3f}', '-t', f'{TOTAL:.3f}', '-i', MUSIC,
    '-filter_complex', f'[1:a]afade=t=out:st={TOTAL-1.2:.3f}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[a]', '-map', '0:v', '-map', '[a]',
    '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{TOTAL:.3f}', out], check=True)
subprocess.run(['rm', '-rf', fr]); print('saved', out)
