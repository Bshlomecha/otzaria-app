# -*- coding: utf-8 -*-
"""סדרת האייקונים של סל"ע — ספרייה · לימוד · עיון — ושלושה נלווים: חיפוש חיבור או מחבר, איתור, חיפוש (סט הבעלים, 28.11).
קו נקי ומעודן (24x24, קו 1.5, קצוות מעוגלים), ברוח הספר הפתוח שבלוגו של אוצריא.
מילוי "var(--ibg)" — רקע מסתיר, כדי שיד או ספר יעמדו לפני מה שמאחוריהם."""

BG = 'fill="var(--ibg, #FFFDF8)"'
DIM = 'stroke-opacity=".45"'


def _open_book(x0, x1, top, bot, mid_top, mid_bot, sag=1.4):
    """ספר פתוח במבט מלפנים, כמו בלוגו: שני דפים שמתעגלים אל השדרה."""
    c = (x0 + x1) / 2
    return (f'M{c} {mid_top}C{c - 2} {mid_top - sag} {x0 + 2.6} {top - .4} {x0} {top}V{bot}'
            f'C{x0 + 2.6} {bot - .7} {c - 2} {bot - .3} {c} {mid_bot}'
            f'C{c + 2} {bot - .3} {x1 - 2.6} {bot - .7} {x1} {bot}V{top}'
            f'C{x1 - 2.6} {top - .4} {c + 2} {mid_top - sag} {c} {mid_top}Z'
            f'M{c} {mid_top}V{mid_bot}')


def _slab(cx, y, w):
    """ספר פתוח שמונח על פניו במבט מלפנים: פני הדפים, ועובי הכרך."""
    return (f'M{cx - w} {y + 1.3}Q{cx - w / 2} {y - .5} {cx} {y + .9}Q{cx + w / 2} {y - .5} {cx + w} {y + 1.3}'
            f'V{y + 2.6}Q{cx + w / 2} {y + 1.4} {cx} {y + 3}Q{cx - w / 2} {y + 1.4} {cx - w} {y + 2.6}Z'
            f'M{cx} {y + .9}V{y + 3}')


# ספרייה — מדף, ועליו ספרים עומדים ישר, בגבהים שונים (28.11)
def _shelf_books():
    tops = [8.2, 4.6, 9.6, 5.8, 8.6, 6.8]
    out = ['<path d="M2.5 20.8h19"/>']
    for i, t in enumerate(tops):
        x = 3.6 + i * 2.95
        out.append(f'<rect x="{x:.2f}" y="{t}" width="2.95" height="{20.8 - t:.1f}" rx=".6"/>')
        out.append(f'<path d="M{x:.2f} {t + 2.6:.1f}h2.95"/>')
    return ''.join(out)


LIB = _shelf_books()

# לימוד — ספר פתוח, עם עובי הדפים משני צדדיו (כבסט החדש של הבעלים, 28.11)
LIMUD = (f'<path d="{_open_book(5.2, 18.8, 4.8, 15.6, 6.1, 16.8, 1.2)}"/>'
         '<path d="M3.2 6.6v11.6c3-.5 6.2-.2 8.8 1.5 2.6-1.7 5.8-2 8.8-1.5V6.6"/>'
         f'<path {DIM} d="M7.4 8.2h2.8M7.4 10.4h2.8M13.8 8.2h2.8M13.8 10.4h2.8"/>')

# עיון — שלושה ספרים פתוחים זה על זה
IYUN = (f'<path {BG} d="{_open_book(3, 21, 14.4, 18.4, 15.5, 19.5, 1.2)}"/>'
        f'<path {BG} d="{_open_book(4, 20, 9.4, 13.4, 10.5, 14.5, 1.2)}"/>'
        f'<path {BG} d="{_open_book(5, 19, 4.4, 8.4, 5.5, 9.5, 1.2)}"/>')

# חיפוש חיבור או מחבר (תיבת החיפוש שבספרייה) — ספר סגור, ועל כריכתו דמות
PULL = ('<rect x="4.6" y="3" width="14.8" height="18" rx="1.8"/>'
        '<path d="M7.6 3v18"/>'
        '<rect x="10.2" y="6" width="6.6" height="6.6" rx="1.3"/>'
        '<circle cx="13.5" cy="8.6" r="1.35"/>'
        '<path d="M11.2 11.7c.4-1.5 1.3-2.1 2.3-2.1s1.9.6 2.3 2.1"/>')

# איתור — שורות וסימנייה
FIND = ('<path d="M3.4 6.4h8.2M3.4 10.4h8.2M3.4 14.4h8.2M3.4 18.4h8.2"/>'
        '<path d="M14.6 3.4h6v17.2l-3-2.9-3 2.9z"/>')

# חיפוש — זכוכית מגדלת
SRCH = ('<circle cx="10.4" cy="10.4" r="6.4"/>'
        '<path stroke-width="2.1" d="M15.2 15.2l5.6 5.6"/>')

SERIES = {'m_lib': LIB, 'm_limud': LIMUD, 'm_iyun': IYUN, 'pull': PULL, 'find': FIND, 'srch': SRCH}
NAMES = {'m_lib': 'ספרייה', 'm_limud': 'לימוד', 'm_iyun': 'עיון',
         'pull': 'חיפוש חיבור או מחבר', 'find': 'איתור', 'srch': 'חיפוש'}


def sheet():
    """גיליון בדיקה: כל אייקון בשלושה גדלים, בצבע הממשק ובזהב."""
    cells = ''
    for k, body in SERIES.items():
        row = ''.join(f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" style="fill:none;stroke:{c};stroke-width:1.5;'
                      f'stroke-linecap:round;stroke-linejoin:round">{body}</svg>'
                      for s, c in ((20, '#4F4539'), (32, '#4F4539'), (96, '#4F4539'), (96, '#9A7424')))
        cells += f'<div class="c"><div class="r">{row}</div><b>{NAMES[k]}</b></div>'
    return ('<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>'
            'body{margin:0;width:1440px;height:900px;background:#FFFDF8;font-family:Segoe UI;--ibg:#FFFDF8}'
            '.g{display:grid;grid-template-columns:1fr 1fr;gap:22px 40px;padding:30px 40px}'
            '.c{border:1px solid #E4D7BD;border-radius:12px;padding:16px 20px}'
            '.r{display:flex;align-items:flex-end;gap:26px}b{display:block;margin-top:8px;font-size:18px;color:#5A3D0A}'
            f'</style></head><body><div class="g">{cells}</div></body></html>')
