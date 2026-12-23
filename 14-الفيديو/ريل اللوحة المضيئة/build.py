# Reel "اللوحة المضيئة الجديدة" (23 Dec 2026, asked by Ihsan): his night clips of the new lit street board
# near the office, then the façade and the hall, cut on the beat of the_mountain-travel-487023, with
# glass caption plates and the closing (three numbers, address, socials) over the static board shot.
# Run: python3 "14-الفيديو/ريل اللوحة المضيئة/build.py"
import subprocess, os, json
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
L = os.path.join(R, '14-الفيديو/مقاطع/المكتب')
FPS, W, H, B = 30, 1080, 1920, 0.50485
DROP = 16.219                                   # music drop, in file time
segs = [  # (clip, start, beats, source window for slow-motion)
 ('المكتب - اللوحة المضيئة ليلاً (لقطة ثابتة).mov',               0.00, 4, None),   # hook from the first frame
 ('المكتب - اللوحة المضيئة ليلاً ثم الواجهة.mov',                 0.00, 4, None),   # drop
 ('المكتب - اللوحة المضيئة ليلاً والسير إلى الواجهة.mov',          0.60, 6, None),
 ('المكتب - الشارع ليلاً واللوحة المضيئة ثم الواجهة.mov',          3.70, 4, None),
 ('المكتب - اللوحة المضيئة ليلاً والسير إلى الواجهة.mov',         13.50, 6, None),   # walk to the façade
 ('المكتب - الواجهة عند الغروب والدخول إلى القاعة.mov',          15.60, 4, None),   # the hall
 ('المكتب - اللوحة المضيئة ليلاً (لقطة ثابتة).mov',               0.00, 11, 2.10),  # closing, slowed and blurred
]
durs = [round(b * B, 4) for _, _, b, _ in segs]
starts = [round(sum(durs[:i]), 4) for i in range(len(durs))]
total = round(sum(durs), 3); END = starts[-1]
M_START = DROP - starts[1]
plates = [[starts[0], starts[1]], [starts[1], starts[3]], [starts[3], starts[4]], [starts[4], starts[5]], [starts[5], END]]
open(os.path.join(D, 'عناصر/_times.js'), 'w').write('window.TIMES=' + json.dumps({'plates': plates, 'end': END}) + ';')

CACHE = os.path.join(D, '.cache'); FR = os.path.join(CACHE, 'layer')
subprocess.run(['rm', '-rf', FR]); os.makedirs(CACHE, exist_ok=True)
subprocess.run(['node', os.path.join(R, '07-أدوات/فيديو/render_anim.js'), os.path.join(D, 'عناصر/طبقة.html'), FR, str(total), str(FPS)], check=True)

inp, fv = [], []
for i, ((f, ss, b, win), d) in enumerate(zip(segs, durs)):
    w = win or d
    inp += ['-ss', str(ss), '-t', str(w + 0.2), '-i', os.path.join(L, f)]
    n = int(round(d * FPS))
    slow = f'setpts=(PTS-STARTPTS)*{d/w:.4f},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,' if win else ''
    blur = ',boxblur=7:2' if win else ''
    fv.append(f'[{i}:v]{slow}fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,eq=contrast=1.06:saturation=1.08{blur},'
              f'trim=end_frame={n},setpts=PTS-STARTPTS[v{i}]')
k = len(segs)
fv.append(''.join(f'[v{i}]' for i in range(k)) + f'concat=n={k}:v=1:a=0[base]')
inp += ['-framerate', str(FPS), '-i', os.path.join(FR, '%04d.png')]
mus = os.path.join(R, '14-الفيديو/موسيقى/the_mountain-travel-487023.mp3')
inp += ['-ss', f'{M_START:.3f}', '-t', str(total + 0.3), '-i', mus]
fv.append(f'[{k}:v]format=rgba[ly]')
fv.append('[base][ly]overlay=0:0:eof_action=repeat,format=yuv420p[vout]')
fv.append(f'[{k+1}:a]aresample=48000,afade=t=in:st=0:d=0.05,afade=t=out:st={total-1.6:.2f}:d=1.6,alimiter=limit=0.89[aout]')
out = os.path.join(D, 'ريل اللوحة المضيئة.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', ';'.join(fv), '-map', '[vout]', '-map', '[aout]',
                '-t', str(total), '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-pix_fmt', 'yuv420p',
                '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
print('ok', total, 's; cuts', starts, 'music from', round(M_START, 3))
