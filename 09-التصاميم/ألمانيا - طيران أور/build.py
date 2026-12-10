# يولّد إعلاني طيران أور المباشر إلى ألمانيا من قالب.html (البطاقة البيضاء)
T = open('قالب.html', encoding='utf-8').read()
F = lambda k, v, sub='': f'<div class="f"><div class="k">{k}</div><div class="v">{v}' + (f'<span class="sub">{sub}</span>' if sub else '') + '</div></div>'
BAG = '<div class="k k2">الأمتعة</div>\n      <ul><li>23 كغم مسجّلة</li><li>7 كغم حقيبة يد</li></ul>'
ADS = {
  'فرانكفورت': dict(TITLE='بغداد – فرانكفورت', PHOTO='أساس - فرانكفورت.png', POS='0 0', CODE='FRA',
     FIELDS='<div class="fields">' + F('الانطلاق', 'من بغداد') + F('الوصول', 'فرانكفورت', 'FRA') + F('تبدأ الرحلات', '17', 'كانون الأول') + '</div>',
     STUB='<div class="k">أيام الرحلات</div>\n      <ul><li>كل خميس</li></ul>\n      ' + BAG),
  'دوسلدورف': dict(TITLE='بغداد – دوسلدورف', PHOTO='أساس - دوسلدورف.png', POS='0 0', CODE='DUS',
     FIELDS='<div class="fields">' + F('الانطلاق', 'من بغداد') + F('الوصول', 'دوسلدورف', 'DUS') + F('الرحلات', 'كل سبت', 'أسبوعياً') + '</div>',
     STUB='<div class="k">أيام الرحلات</div>\n      <ul><li>كل سبت</li></ul>\n      ' + BAG),
}
for dest, d in ADS.items():
    h = T
    for k, v in {**d, 'DEST': dest}.items():
        h = h.replace('{' + k + '}', v)
    open(f'إعلان - {dest}.html', 'w', encoding='utf-8').write(h)
    print('ok', dest)
