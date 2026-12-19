"""موشن "السعر الرسمي وخصم إضافي" (19 كانون الأول 2026): ريل 1080x1920 بفويس أوفر Mazen Lawand من ElevenLabs.
يرسم موشن.html إطاراً بإطار (window.seek) ثم يركّبه مع الصوت (يبدأ عند 0.3 ث) وموسيقى the_mountain-travel-487023
من 12.219 (الانطلاقة عند 4.0 ث مع أول بطاقة)، منخفضة تحت الكلام وترتفع في الختام. ويُصدَّر بمقاسين: 9:16 و4:5 (قص y=230)."""
import subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 37.5; FPS = 30
VO = os.path.join(HERE, 'صوت', 'الفويس أوفر - ElevenLabs Mazen Lawand.mp3'); VO_AT = 0.3
MUSIC = os.path.join(HERE, '..', 'موسيقى', 'the_mountain-travel-487023.mp3'); M0 = 12.219
VO_END = 34.3  # music rises after the last word
fr = os.path.join(HERE, '.cache', 'frames'); subprocess.run(['rm', '-rf', fr])
subprocess.run(['node', os.path.join(HERE, '..', '..', '07-أدوات', 'فيديو', 'render_anim.js'), os.path.join(HERE, 'موشن.html'), fr, f'{TOTAL}', str(FPS)], check=True)
out = os.path.join(HERE, 'السعر الرسمي وخصم إضافي 9x16.mp4')
d = int(VO_AT * 1000)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fr, '%04d.png'),
    '-ss', f'{M0}', '-t', f'{TOTAL}', '-i', MUSIC, '-i', VO,
    '-filter_complex',
    f"[1:a]aresample=48000,loudnorm=I=-16:TP=-2,volume='if(lt(t,{VO_END}),0.2,min(0.7,0.2+(t-{VO_END})*0.8))':eval=frame,"
    f"afade=t=out:st={TOTAL-1.6}:d=1.6[m];[2:a]aresample=48000,loudnorm=I=-16:TP=-2,adelay={d}|{d}[v];"
    f"[m][v]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]",
    '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{TOTAL}', out], check=True)
out45 = os.path.join(HERE, 'السعر الرسمي وخصم إضافي 4x5.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'crop=1080:1350:0:230', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow',
    '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', out45], check=True)
subprocess.run(['rm', '-rf', fr])
print('saved', out, out45)
