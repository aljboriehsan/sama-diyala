# يولّد نسخ "أبيض جلوس" لوجهات تركيا والواجهة (يُشغَّل بعد build.py وbuild_discount.py)
# الأبيض اللامع بدل الذهبي، والسماء حول القوس خضراء فاقعة (../أساس - أخضر فاقع.png)، والترويسة بيضاء
import os
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [('0 - الواجهة', '0 - الواجهة'), ('1 - إسطنبول (بعد الخصم)', '1 - إسطنبول'), ('2 - إسطنبول صبيحة (بعد الخصم)', '2 - إسطنبول صبيحة'),
         ('3 - أنقرة (بعد الخصم)', '3 - أنقرة'), ('4 - أنطاليا (بعد الخصم)', '4 - أنطاليا'), ('5 - سامسون (بعد الخصم)', '5 - سامسون')]
css = '''
/* الأبيض اللامع بدل الذهبي، والسماء خضراء فاقعة */
.gold{background:var(--whiteg)!important}
.lockup .nm,.tag{color:#fff!important}
.ia{filter:brightness(0) invert(1)}
.sep{background:linear-gradient(180deg,rgba(255,255,255,0),#fff 18%,#fff 82%,rgba(255,255,255,0))!important}
.apt{color:#fff!important}
.apt i{background:linear-gradient(90deg,rgba(255,255,255,0),#fff)!important}
.dt{border-color:rgba(255,255,255,.55)!important}
.dt .v.tm{color:#fff!important}
.dsc .tg{color:#fff!important}
.bar .a{background:#0E4D2C!important;color:#fff!important}
.bar .a::after{opacity:.25}
.ch2{border-color:rgba(255,255,255,.7)!important}
.ch2 small,.swipe b{color:#fff!important}
.swipe b{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:2px}
'''
for src, dst in FILES:
    s = open(os.path.join(HERE, src + '.html')).read()
    s = s.replace('url("../أساس - بلا شعار العراقية.png")', 'url("../أساس - أخضر فاقع.png")')
    assert 'أخضر فاقع' in s, src
    s = s.replace('الرمز - أخضر.svg" alt=""><div class="nm">', 'الرمز - أبيض.svg" alt=""><div class="nm">', 1)
    s = s.replace('</style>', css + '</style>', 1)
    open(os.path.join(HERE, dst + ' (أبيض جلوس).html'), 'w').write(s)
    print('ok', dst)
