// يرسم سطر نص بخط تجوال على خلفية شفافة: node نص.js "<النص>" <الوزن> <اللون> <الخرج.png> [rtl|ltr]
const {chromium}=require('playwright');
(async()=>{const [txt,w,col,out,dir]=process.argv.slice(2);
const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:3000,height:600}});
const html=`<html><head><style>
@font-face{font-family:T;font-weight:800;src:url("file:///home/user/sama-diyala/07-أدوات/خطوط/tajawal-arabic-800-normal.woff2");unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF}
@font-face{font-family:T;font-weight:800;src:url("file:///home/user/sama-diyala/07-أدوات/خطوط/tajawal-latin-800-normal.woff2");unicode-range:U+0000-00FF}
@font-face{font-family:T;font-weight:700;src:url("file:///home/user/sama-diyala/07-أدوات/خطوط/tajawal-arabic-700-normal.woff2");unicode-range:U+0600-06FF,U+FB50-FDFF,U+FE70-FEFF}
@font-face{font-family:T;font-weight:700;src:url("file:///home/user/sama-diyala/07-أدوات/خطوط/tajawal-latin-700-normal.woff2");unicode-range:U+0000-00FF}
html,body{margin:0;background:transparent}
#t{display:inline-block;padding:60px;font-family:T;font-weight:${w};font-size:220px;line-height:1.6;color:${col};white-space:nowrap;direction:${dir||'rtl'}}
</style></head><body><span id="t"></span></body></html>`;
const fs=require('fs'),path=require('path');const hf=path.join(path.dirname(out),'_page.html');fs.writeFileSync(hf,html);await p.goto('file://'+hf);await p.evaluate(t=>document.getElementById('t').textContent=t,txt);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await (await p.$('#t')).screenshot({path:out,omitBackground:true});await b.close();})();
