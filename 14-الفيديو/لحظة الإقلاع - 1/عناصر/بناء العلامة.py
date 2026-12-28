# Quiet end mark for "لحظة الإقلاع": green lockup + two-line agent line + first number, transparent 1080x1920.
import sys; sys.path.insert(0,'../../../07-أدوات')
import social_post as sp
sp.LOGO_G='../../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - أخضر.svg'
sp.BASE=sp.BASE.replace('../../07-أدوات/','../../../07-أدوات/').replace('width:1080px;height:1350px','width:1080px;height:1920px')
body=f'''<div class="s" style="background:transparent">
<div class="glow"></div>
{sp.brand(False)}
<div class="ph"><i>{sp.wa('#fff')}</i><span>{sp.NUMBERS[0]}</span></div></div>'''
css='''body,html{background:transparent!important}
.brand{top:auto;bottom:540px}
.lockup img{height:84px}.lockup .nm{font-size:64px}
.glow{position:absolute;left:90px;right:90px;bottom:410px;height:420px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(255,255,255,.42),rgba(255,255,255,.18) 45%,rgba(255,255,255,0));}
.ph{position:absolute;left:0;right:0;bottom:458px;display:flex;justify-content:center;align-items:center;gap:12px;direction:ltr;
 font-family:T;font-weight:700;font-size:40px;color:#0E4D2C;word-spacing:-4px}
.ph i{width:46px;height:46px;border-radius:50%;background:#0E4D2C;display:flex;align-items:center;justify-content:center}
.ph i svg{width:28px;height:28px}'''
open('العلامة.html','w').write(sp.page(body,css))
