# Staff avatar with a department name under the symbol (black variant). Usage: python3 قسم.py "الحسابات"
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../07-أدوات'))
from social_post import FONTS
D=os.path.dirname(os.path.abspath(__file__)); dep=sys.argv[1]
html=f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONTS}
*{{margin:0;padding:0}} html,body{{width:1024px;height:1024px;overflow:hidden;background:#000}}
img{{position:absolute;left:0;top:-56px;width:1024px;height:1024px}}
.d{{position:absolute;left:0;right:0;top:790px;text-align:center;font-family:T;font-weight:800;font-size:86px;line-height:1;color:#fff}}
</style></head><body><img src="6 - أسود.svg"><div class="d">{dep}</div>
<script>document.fonts.ready.then(()=>document.body.dataset.ready='1')</script></body></html>'''
open(os.path.join(D,f'6 - أسود - {dep}.html'),'w').write(html)
