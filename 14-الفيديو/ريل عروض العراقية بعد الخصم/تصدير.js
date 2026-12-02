// يرسم ريل عروض العراقية إطاراً بإطار ثم يركّبه مع الموسيقى بـ ffmpeg
// الاستخدام: node تصدير.js <مجلد الإطارات> <ملف الخرج.mp4> [skip=ankara,moscow]
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path'); const {execFileSync}=require('child_process');
(async()=>{
  const [frames,outFile,skip='']=process.argv.slice(2); const FPS=30;
  fs.rmSync(frames,{recursive:true,force:true}); fs.mkdirSync(frames,{recursive:true});
  const b=await chromium.launch({args:['--allow-file-access-from-files']});
  const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto('file://'+path.resolve(__dirname,'ريل.html')+(skip?'?skip='+skip:''));
  await p.waitForFunction(()=>document.body.dataset.ready==='1');
  const total=await p.evaluate(()=>window.TOTAL); const n=Math.round(total*FPS);
  for(let i=0;i<n;i++){ await p.evaluate(t=>window.seek(t),i/FPS); await p.screenshot({path:path.join(frames,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:93}); }
  await b.close();
  const music=path.resolve(__dirname,'../موسيقى/apalonbeats-travel-travel-music-597093.mp3');
  const START=23.389;   // 26.839 (دخول الإيقاع) ناقص 4 ضربات طبل (3.45 ث) = نهاية المقدمة
  execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',String(FPS),'-i',path.join(frames,'%04d.jpg'),'-ss',String(START),'-t',String(total),'-i',music,
    '-filter_complex',`[1:a]afade=t=in:st=0:d=0.08,afade=t=out:st=${(total-1.6).toFixed(2)}:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11[a]`,
    '-map','0:v','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium','-profile:v','high','-movflags','+faststart','-c:a','aac','-b:a','192k','-ar','48000','-shortest',outFile],{stdio:'inherit'});
  console.log('done',n,'frames',total.toFixed(2),'s');
})();
