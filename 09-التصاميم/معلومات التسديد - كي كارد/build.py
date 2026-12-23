# Payment info image for travellers: QiCard (Mastercard) number and holder name, in our identity.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../07-أدوات'))
from social_post import *
D=os.path.dirname(os.path.abspath(__file__))
CARD_NO='8748 452 045'
NAME_EN='Jasim Mohammed Saadoon'
NAME_AR='جاسم محمد سعدون'
ACC_NO='0774 034 5222'  # accounts department WhatsApp
QI='../../06-مصادر-الشعار/QiCard/'
css=f'''
body{{background:{LG}}}
.s{{background:radial-gradient(1200px 700px at 50% 10%,#fff,{LG} 70%)}}
.ttl{{position:absolute;left:0;right:0;top:300px;text-align:center;color:{G};font-weight:800;font-size:66px;line-height:1.1}}
.sub{{position:absolute;left:0;right:0;top:384px;text-align:center;color:{DG};font-weight:700;font-size:32px}}
.panel{{position:absolute;left:70px;right:70px;top:452px;height:720px;background:#fff;border-radius:34px;box-shadow:0 18px 50px rgba(14,77,44,.13);display:flex;flex-direction:column;align-items:center}}
.panel .qlogo{{height:104px;margin-top:38px;display:block}}
.card{{position:relative;margin-top:34px;width:820px;height:500px;border-radius:30px;overflow:hidden;color:#fff;
 background:linear-gradient(135deg,#17653C 0%,{G} 55%,#093A20 100%);box-shadow:0 14px 34px rgba(9,58,32,.35)}}
.card:before{{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.22),rgba(255,255,255,0) 42%)}}
.card .st{{position:absolute;left:-80px;right:-80px;bottom:-8px;height:30px;transform:rotate(-2deg)}}
.card .st b{{position:absolute;left:0;right:0;display:block}}
.card .q{{position:absolute;left:44px;top:40px;height:78px}}
.card .mc{{position:absolute;right:46px;top:52px;direction:ltr;font-weight:700;font-size:30px;letter-spacing:.5px;opacity:.95}}
.card .lb{{position:absolute;right:46px;font-weight:500;font-size:27px;color:#D9E9DD}}
.card .no{{position:absolute;left:0;right:0;top:196px;text-align:center;direction:ltr;font-weight:800;font-size:92px;letter-spacing:4px;word-spacing:6px;
 background:linear-gradient(180deg,#F6E3A8,{GOLD} 55%,#B89038);-webkit-background-clip:text;background-clip:text;color:transparent}}
.card .nm{{position:absolute;right:46px;left:46px;top:362px;display:flex;flex-direction:column;align-items:flex-start;gap:6px;white-space:nowrap}}
.card .nm .ar{{font-weight:800;font-size:40px}}
.card .nm .en{{direction:ltr;font-weight:700;font-size:31px;letter-spacing:1px;opacity:.95}}
.after{{position:absolute;left:0;right:0;top:1200px;text-align:center;color:{G};font-weight:700;font-size:31px}}
.pill{{position:absolute;left:50%;top:1256px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;padding:12px 34px 14px 26px;border-radius:99px;
 background:{G};color:#fff;direction:ltr;font-weight:800;font-size:38px;word-spacing:-3px;white-space:nowrap}}
.pill i{{width:46px;height:46px;border-radius:50%;background:{GOLD};display:flex;align-items:center;justify-content:center}}
.pill i svg{{width:28px;height:28px}}
'''
body=f'''<div class="s">{brand(False)}
<div class="ttl">معلومات التسديد</div>
<div class="sub">حوّل المبلغ إلى حساب كي كارد التالي</div>
<div class="panel"><img class="qlogo" src="{QI}QiCard - الشعار الكامل (شفاف).png" alt="">
 <div class="card"><div class="st"><b style="top:0;height:8px;background:{GOLD}"></b><b style="top:14px;height:14px;background:{M}"></b></div>
  <img class="q" src="{QI}QiCard - الرمز (شفاف).png" alt="">
  <div class="mc">Mastercard</div>
  <div class="lb" style="top:150px">رقم الحساب</div>
  <div class="no">{CARD_NO}</div>
  <div class="lb" style="top:322px">اسم المستلم</div>
  <div class="nm"><span class="ar">{NAME_AR}</span><span class="en">{NAME_EN}</span></div>
 </div></div>
<div class="after">بعد التحويل، أرسل صورة الوصل على واتساب قسم الحسابات</div>
<div class="pill"><i>{wa(G)}</i>{ACC_NO}</div>
</div>'''
open(os.path.join(D,'معلومات التسديد.html'),'w').write(page(body,css))
