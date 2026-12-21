"""موشن "داخل العراق 125,000" (ريل 1080x1920، 15.1 ث): خريطة العراق وثلاث طائرات من بغداد إلى أربيل والسليمانية والبصرة،
تصل كل واحدة على ضربة (من الانطلاقة 2.02 ث) بختم 125,000، ثم بطاقة المقارنة (ذهاب 125,000 وذهاب وإياب 200,000)، ثم الختام. موسيقى the_mountain-travel-487023."""
import subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
B = 0.50485; TOTAL = 30 * B; FPS = 30
MUSIC = os.path.join(HERE, '..', 'موسيقى', 'the_mountain-travel-487023.mp3'); M0 = 16.219 - 4 * B
fr = os.path.join(HERE, '.cache', 'frames'); subprocess.run(['rm', '-rf', fr])
subprocess.run(['node', os.path.join(HERE, '..', '..', '07-أدوات', 'فيديو', 'render_anim.js'), os.path.join(HERE, 'موشن.html'), fr, f'{TOTAL:.3f}', str(FPS)], check=True)
out = os.path.join(HERE, 'داخل العراق 125,000.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fr, '%04d.png'), '-ss', f'{M0:.3f}', '-t', f'{TOTAL:.3f}', '-i', MUSIC,
    '-filter_complex', f'[1:a]afade=t=out:st={TOTAL-1.5:.3f}:d=1.5,loudnorm=I=-14:TP=-1.5:LRA=11[a]', '-map', '0:v', '-map', '[a]',
    '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{TOTAL:.3f}', out], check=True)
print('saved', out)
