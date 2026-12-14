"""يمزج الفويس أوفر (بوقفات بين الجمل) مع موسيقى nastelbom من الثانية 108، والموسيقى تنخفض تحت الكلام."""
import subprocess
VO = 'صوت/الفويس أوفر - بوقفات بين الجمل.wav'
MU = '../موسيقى/nastelbom-cinematic-cinematic-music-481606.mp3'
OUT = 'remotion/public/mix.wav'
TOTAL = 36.0
fc = (f"[1:a]atrim=start=108:duration={TOTAL},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
      f"volume=0.32,afade=t=in:d=1,afade=t=out:st={TOTAL-2}:d=2[m];"
      "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,asplit=2[v][sc];"
      "[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[md];"
      f"[v][md]amix=inputs=2:normalize=0:duration=longest,atrim=duration={TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[o]")
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', VO, '-i', MU, '-filter_complex', fc, '-map', '[o]',
                '-ar', '48000', '-c:a', 'pcm_s16le', OUT], check=True)
print('ok')
