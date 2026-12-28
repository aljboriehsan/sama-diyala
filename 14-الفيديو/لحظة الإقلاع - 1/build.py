# "لحظة الإقلاع" episode 1: three continuous shots from the Iraqi Airways runway clip, no text,
# a quiet end mark in the last seconds. Music from our library: its launch lands on the takeoff shot,
# and it fades out under the end mark.
import subprocess
SRC='../مقاطع/الطائرات/العراقية - على المدرج والإقلاع.mp4'
SHOTS=[(22.6,27.9),(28.05,32.1),(32.25,41.1)]   # tail reveal + taxi, runway roll, takeoff climb
MARK_IN=15.4; FADE=0.7
OUT='لحظة الإقلاع - 1.mp4'
MUSIC='../موسيقى/the_mountain-travel-487023.mp3'; LAUNCH=16.219   # drum launch in the track
dur=sum(b-a for a,b in SHOTS)
takeoff=sum(b-a for a,b in SHOTS[:2])        # start of the takeoff shot in the edit
m0=LAUNCH-takeoff
v=''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6[s{i}];" for i,(a,b) in enumerate(SHOTS))
v+=''.join(f'[s{i}]' for i in range(len(SHOTS)))+f'concat=n={len(SHOTS)}:v=1:a=0[base];'
a=f"[2:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.15,afade=t=out:st={MARK_IN}:d={dur-MARK_IN:.2f}[a]"
v+=f"[1:v]format=rgba,fade=t=in:st={MARK_IN}:d={FADE}:alpha=1[mk];[base][mk]overlay=0:0:format=auto,format=yuv420p[v]"
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-loop','1','-t',f'{dur:.3f}','-i','عناصر/العلامة.png',
 '-ss',f'{m0:.3f}','-t',f'{dur:.3f}','-i',MUSIC,
 '-filter_complex',v+';'+a,'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','17','-r','30',
 '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],check=True)
print(OUT, round(dur,2))
