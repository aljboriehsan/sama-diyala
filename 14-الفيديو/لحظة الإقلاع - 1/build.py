# "لحظة الإقلاع" episode 1: three continuous shots from the Iraqi Airways runway clip, no text,
# a quiet end mark in the last seconds, silent audio (the song is added inside Facebook/Instagram).
import subprocess
SRC='../مقاطع/الطائرات/العراقية - على المدرج والإقلاع.mp4'
SHOTS=[(22.6,27.9),(28.05,32.1),(32.25,41.1)]   # tail reveal + taxi, runway roll, takeoff climb
MARK_IN=15.4; FADE=0.7
OUT='لحظة الإقلاع - 1.mp4'
dur=sum(b-a for a,b in SHOTS)
v=''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6[s{i}];" for i,(a,b) in enumerate(SHOTS))
v+=''.join(f'[s{i}]' for i in range(len(SHOTS)))+f'concat=n={len(SHOTS)}:v=1:a=0[base];'
v+=f"[1:v]format=rgba,fade=t=in:st={MARK_IN}:d={FADE}:alpha=1[mk];[base][mk]overlay=0:0:format=auto,format=yuv420p[v]"
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-loop','1','-t',f'{dur:.3f}','-i','عناصر/العلامة.png',
 '-f','lavfi','-t',f'{dur:.3f}','-i','anullsrc=r=48000:cl=stereo',
 '-filter_complex',v,'-map','[v]','-map','2:a','-c:v','libx264','-preset','slow','-crf','17','-r','30',
 '-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',OUT],check=True)
print(OUT, round(dur,2))
