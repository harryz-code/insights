"""Stanford deep dive, posts 40-45 and recap 46 (Dec 26-31, 2026)."""
import sys, os
sys.path.insert(0, '/root/.claude/skills/synced/870128bb-bb62-452b-80db-4cf0df79ca71_d02992f8-1f33-4288-a9ab-ed78ce360f9c/napkin-insights/scripts')
from napkin import *

KICK = 'EDUCATION · DEC 2026'
SVG = lambda g: f"<svg style='position:absolute;left:0;top:0' width='{W}' height='{H}'>{''.join(g)}</svg>"

def name_cell(slug, text, h=34, w=220):
    if slug and has_logo(slug):
        return logo_img(slug, h, w)
    return f"<span style='font-size:21px;font-weight:600;color:{INK};letter-spacing:-.01em'>{text}</span>"

# ---------- 40: endowment per student ----------
def c40():
    rows = [('princeton', 'Princeton', 3.750669, '$3.8M'), (None, 'Yale', 2.714107, '$2.7M'),
            ('stanford', 'Stanford', 2.135335, '$2.1M'), ('harvard', 'Harvard', 2.133974, '$2.1M'),
            ('mit', 'MIT', 2.0865, '$2.1M'), (None, 'Notre Dame', 1.399873, '$1.4M')]
    top, rh = 520, 104
    lx, lw = 70, 250
    bx, bmax = 340, 560
    sc = bmax / 4.0
    el = []
    for i, (s, n, v, lab) in enumerate(rows):
        y = top + i * rh; cy = y + rh / 2
        star = n == 'Stanford'
        el.append(f"<div style='position:absolute;left:{lx}px;top:{y}px;width:{lw}px;height:{rh}px;display:flex;align-items:center'>{name_cell(s, n, 34, lw-30)}</div>")
        w = v * sc
        col = SIG if star else (NAVY if n == 'Harvard' else STEEL)
        el.append(f"<div style='position:absolute;left:{bx}px;top:{cy-17:.1f}px;width:{w:.1f}px;height:34px;border-radius:8px;background:{col}'></div>"
                  f"<div style='position:absolute;left:{bx+w+14:.1f}px;top:{cy-17:.1f}px;height:34px;display:flex;align-items:center;font-size:{26 if star else 22}px;font-weight:700;color:{SIG if star else INK}'>{lab}</div>")
    # bracket Stanford vs Harvard
    y1 = top + 2 * rh + rh / 2; y2 = top + 3 * rh + rh / 2
    bxr = bx + 2.135335 * sc + 110
    el.append(SVG([f"<path d='M{bxr},{y1} L{bxr+14},{y1} L{bxr+14},{y2} L{bxr},{y2}' fill='none' stroke='{INK}' stroke-width='2'/>"]))
    el.append(f"<div style='position:absolute;left:{bxr+28:.0f}px;top:{(y1+y2)/2-30:.0f}px;font-size:19px;line-height:1.3;color:{INK};font-weight:600'>Stanford ahead<br>by about $1,400</div>")
    el.append(LBL('ENDOWMENT PER STUDENT', bx, top - 36))
    el.append(f"<div style='position:absolute;left:{bx}px;top:{top-6}px;height:{len(rows)*rh+12}px;border-left:2px solid {INK}'></div>")
    body = head(KICK, T('Stanford', ' is as rich as Harvard per student. Princeton beats both.'),
                "University endowment per full-time student at the end of fiscal 2024, the latest per-student figures. Stanford and Harvard are about $1,400 apart.", title_size=62)
    body += ''.join(el)
    body += foot("Endowment value at the end of fiscal 2024 divided by full-time-equivalent students in fall 2023. Both have gained since: in the year to June 2026 Stanford's main investment pool returned 31.7% and Harvard's endowment 27.1%.",
                 "Sources: Wikipedia, list of US colleges and universities by endowment (endowment per student, fiscal 2024); Stanford Report (Sep 24, 2026); Universal Asset Owners (Harvard).")
    return page(body)

# ---------- 41: payout per student vs what students pay ----------
def c41():
    bars = [('Net student income', 'student income<br>after financial aid', 48.337, '$48K', STEEL),
            ('Undergraduate tuition', 'full sticker price', 65.127, '$65K', NAVY),
            ('Endowment payout', 'spent on operations', 111.307, '$111K', SIG)]
    x0, base, top = 150, 1110, 560
    vmax = 120; Y = lambda v: base - v / vmax * (base - top)
    cw, gap = 220, 70
    g = []
    for v in (0, 25, 50, 75, 100):
        g.append(f"<line x1='{x0-20}' x2='{W-70}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='{LINE}' stroke-width='1.5'/>"
                 f"<text x='{x0-30}' y='{Y(v)+6:.1f}' text-anchor='end' font-size='18' fill='{MUT}' font-family='GSans'>{'$0' if v == 0 else f'${v}K'}</text>")
    el = []
    for i, (n, sub, v, lab, col) in enumerate(bars):
        x = x0 + 40 + i * (cw + gap)
        star = col == SIG
        g.append(f"<rect x='{x}' y='{Y(v):.1f}' width='{cw}' height='{base-Y(v):.1f}' rx='10' fill='{col}'/>")
        el.append(f"<div style='position:absolute;left:{x}px;width:{cw}px;top:{Y(v)-(64 if star else 48):.1f}px;text-align:center;font-family:{'Realm' if star else 'GSans'};font-weight:{500 if star else 700};font-size:{56 if star else 30}px;line-height:1;color:{SIG if star else INK}'>{lab}</div>"
                  f"<div style='position:absolute;left:{x-20}px;width:{cw+40}px;top:{base+16}px;text-align:center;font-size:21px;font-weight:700;color:{INK}'>{n}</div>"
                  f"<div style='position:absolute;left:{x-20}px;width:{cw+40}px;top:{base+46}px;text-align:center;font-size:17px;line-height:1.3;color:{MUT}'>{sub}</div>")
    g.append(f"<line x1='{x0-20}' x2='{W-70}' y1='{base}' y2='{base}' stroke='{INK}' stroke-width='2'/>")
    body = head(KICK, T('Stanford', "'s endowment pays out $111K per student, 1.7x full tuition"),
                "Fiscal 2025, per student (17,487 in fall 2024): endowment payout into operations, undergraduate tuition, and Stanford's student income after aid.", title_size=62)
    body += SVG(g) + ''.join(el) + LBL('PER STUDENT, FISCAL 2025', x0 - 70, top - 70)
    body += foot("Per-student figures divide university totals by all undergraduate and graduate students. Endowment payout ($1.95B) doesn't all go to students: over 75% of it is restricted by purpose. It covered 21% of Stanford's operating costs. Net student income ($845M) is Stanford's reported student income for undergraduates and graduate students, less than half the payout.",
                 "Source: Stanford University Annual Financial Report, fiscal year ended Aug 31, 2025.")
    return page(body)

# ---------- 42: a Stanford dollar ----------
def c42():
    segs = [('Patient care', 'Stanford Health Care and the children\u2019s hospital', 12060, '62¢', '$12.1B', STEEL),
            ('Endowment and other investments', 'paid into operations', 2417, '12¢', '$2.4B', NAVY),
            ('Sponsored research', 'grants and contracts, incl. SLAC', 2332, '12¢', '$2.3B', STEEL),
            ('Gifts and other income', 'gifts, program fees, other', 1737, '9¢', '$1.7B', STEEL),
            ('Students', 'student income after aid', 845, '4¢', '$0.8B', SIG)]
    tot = 19391
    x, cwid = 120, 200
    base, topy = 1150, 470
    k = (base - topy) / tot
    y = base; el = []; cents = []
    for i, (n, sub, v, c, d, col) in enumerate(segs):
        h = v * k; y0 = y - h
        r = '0 0 14px 14px' if i == 0 else ('14px 14px 0 0' if i == len(segs) - 1 else '0')
        el.append(f"<div style='position:absolute;left:{x}px;top:{y0+1.5:.1f}px;width:{cwid}px;height:{h-3:.1f}px;border-radius:{r};background:{col}'></div>")
        cents.append(y0 + h / 2); y = y0
    # label positions: spread upper small segments
    ly = list(cents)
    # top segments are small; force spacing 76px going upward from segment 1
    for i in range(1, len(ly)):
        ly[i] = min(ly[i], ly[i - 1] - 84)
    ly[0] = cents[0]
    for (n, sub, v, c, d, col), cy, l in zip(segs, cents, ly):
        star = col == SIG
        lx = x + cwid + 70
        el.append(SVG([f"<path d='M{x+cwid+6},{cy:.1f} C{x+cwid+36},{cy:.1f} {x+cwid+36},{l:.1f} {lx-8},{l:.1f}' fill='none' stroke='{SIG if star else STEEL}' stroke-width='1.8'/>"]))
        el.append(f"<div style='position:absolute;left:{lx}px;top:{l-30:.1f}px;display:flex;align-items:baseline;gap:18px'>"
                  f"<span style='font-family:Realm;font-weight:500;font-size:{56 if star else 44}px;line-height:1;color:{SIG if star else INK};min-width:96px'>{c}</span>"
                  f"<span><span style='font-size:22px;font-weight:700;color:{INK}'>{n}</span> <span style='font-size:19px;color:{MUT}'>{d}</span><br>"
                  f"<span style='font-size:17px;color:{MUT}'>{sub}</span></span></div>")
    el.append(f"<div style='position:absolute;left:{x}px;width:{cwid}px;top:{topy-58}px;text-align:center;font-size:20px;font-weight:700;color:{INK}'>$1 of revenue</div>")
    body = head(KICK, 'Counting hospitals, students bring in 4¢ of every ' + T('Stanford', ' dollar'),
                "Stanford's fiscal 2025 operating revenue, $19.4B including Stanford Health Care and Lucile Packard Children's Hospital, in cents per dollar.", title_size=58)
    body += ''.join(el)
    body += foot("Fiscal year ended Aug 31, 2025. Cents are rounded, so they add to 99. Gifts and other income combines gifts for operations, gift money released from restrictions, special program fees and other income.",
                 "Source: Stanford University Annual Financial Report, fiscal year ended Aug 31, 2025 (consolidated statement of activities).")
    return page(body)

# ---------- 43: research money ----------
def c43():
    yrs = [('2021', 1681), ('2022', 1812), ('2023', 2013), ('2024', 2208), ('2025', 2332)]
    x0, base, top = 150, 1110, 520
    vmax = 2500; Y = lambda v: base - v / vmax * (base - top)
    cw, step = 120, 165
    g = []; el = []
    for v in (0, 500, 1000, 1500, 2000, 2500):
        g.append(f"<line x1='{x0-10}' x2='{W-70}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='{LINE}' stroke-width='1.5'/>"
                 f"<text x='{x0-22}' y='{Y(v)+6:.1f}' text-anchor='end' font-size='18' fill='{MUT}' font-family='GSans'>{'$0' if v == 0 else f'${v/1000:.1f}B'}</text>")
    for i, (yr, v) in enumerate(yrs):
        x = x0 + 30 + i * step
        last = i == len(yrs) - 1
        if last:
            g.append(f"<rect x='{x}' y='{Y(2208):.1f}' width='{cw}' height='{base-Y(2208):.1f}' rx='0' fill='{NAVY}'/>")
            g.append(f"<rect x='{x}' y='{Y(v):.1f}' width='{cw}' height='{Y(2208)-Y(v):.1f}' fill='{SIG}'/>")
        else:
            g.append(f"<rect x='{x}' y='{Y(v):.1f}' width='{cw}' height='{base-Y(v):.1f}' fill='{NAVY if i == 3 else STEEL}'/>")
        lab = f'${v/1000:.1f}B'
        g.append(f"<text x='{x+cw/2}' y='{Y(v)-14:.1f}' text-anchor='middle' font-size='24' font-weight='700' fill='{INK}' font-family='GSans'>{lab}</text>")
        g.append(f"<text x='{x+cw/2}' y='{base+34}' text-anchor='middle' font-size='20' font-weight='600' fill='{INK}' font-family='GSans'>{yr}</text>")
    # annotation for 2025 increment
    xl = x0 + 30 + 4 * step
    ym = (Y(2208) + Y(2332)) / 2
    ya = Y(2450)
    g.append(f"<path d='M{x0+500},{ya:.1f} L{xl-34},{ya:.1f} L{xl-6},{ym:.1f}' fill='none' stroke='{INK}' stroke-width='1.6'/>")
    el.append(f"<div style='position:absolute;left:{x0+40}px;width:460px;top:{ya-34:.1f}px;font-size:20px;line-height:1.35;color:{INK};background:{BG}'>"
              f"<b style='font-size:26px'>2025: SLAC up $121M</b><br>rest of Stanford down $4M</div>")
    g.append(f"<line x1='{x0-10}' x2='{W-70}' y1='{base}' y2='{base}' stroke='{INK}' stroke-width='2'/>")
    body = head(KICK, 'In 2025, one lab brought in most of ' + T('Stanford', "'s research growth"),
                "Stanford's sponsored research revenue by fiscal year. In 2025 it rose $124M; funding for SLAC, the Energy Department lab Stanford runs, rose $121M.", title_size=60)
    body += SVG(g) + ''.join(el) + LBL('SPONSORED RESEARCH REVENUE', x0 - 70, top - 64)
    body += foot("Fiscal years end Aug 31. Stanford's report says research money outside SLAC fell $4M (its parts don't add exactly to the total), partly because 2024 included a one-time $51M FEMA reimbursement for COVID costs; without it, the rest grew $47M (3%). In June 2026 Stanford said non-federal research funding is on track to pass federal funding for the first time.",
                 "Sources: Stanford University Annual Financial Report, fiscal 2025; Stanford Report (Jun 16, 2026).")
    return page(body)

# ---------- 44: endowment tax ----------
def c44():
    rows = [(None, 'Yale', 350), ('harvard', 'Harvard', 300), ('stanford', 'Stanford', 250), ('mit', 'MIT', 200)]
    top, rh = 560, 120
    lx, lw = 70, 240
    bx, bmax = 330, 560
    sc = bmax / 400
    el = []
    for i, (s, n, v) in enumerate(rows):
        y = top + i * rh; cy = y + rh / 2
        star = n == 'Stanford'
        el.append(f"<div style='position:absolute;left:{lx}px;top:{y}px;width:{lw}px;height:{rh}px;display:flex;align-items:center'>{name_cell(s, n, 34, lw-30)}</div>")
        w = v * sc
        el.append(f"<div style='position:absolute;left:{bx}px;top:{cy-20:.1f}px;width:{w:.1f}px;height:40px;border-radius:8px;background:{SIG if star else STEEL}'></div>"
                  f"<div style='position:absolute;left:{bx+w+14:.1f}px;top:{cy-20:.1f}px;height:40px;display:flex;align-items:center;font-size:{28 if star else 23}px;font-weight:700;color:{SIG if star else INK}'>about ${v}M</div>")
    # $140M reference
    xr = bx + 140 * sc
    yb = top + len(rows) * rh
    el.append(SVG([f"<line x1='{xr:.1f}' x2='{xr:.1f}' y1='{top-10}' y2='{yb+8}' stroke='{INK}' stroke-width='2' stroke-dasharray='7 6'/>"]))
    el.append(f"<div style='position:absolute;left:{xr-150:.0f}px;width:300px;top:{yb+18}px;text-align:center;font-size:18px;line-height:1.35;color:{INK}'><b>$140M</b><br><span style='color:{MUT}'>Stanford's 2025-26 budget cut,<br>for scale</span></div>")
    el.append(f"<div style='position:absolute;left:{bx}px;top:{top-6}px;height:{len(rows)*rh+12}px;border-left:2px solid {INK}'></div>")
    el.append(LBL('ESTIMATED ENDOWMENT TAX PER YEAR, FROM FISCAL 2027', bx, top - 40))
    body = head(KICK, T('Stanford', "'s endowment tax will be almost twice its budget cut"),
                "Estimated yearly endowment tax once the rate rises from 1.4% to 8% in fiscal 2027. The dashed line marks the $140M Stanford cut from its 2025-26 budget.", title_size=62)
    body += ''.join(el)
    body += foot("Stanford's estimate is its own; the others are as compiled by TaxProf Blog from each school's reports (MIT's is from 2025). The 8% rate applies to schools with more than $2M of endowment per student. Brown pays 4%, and Princeton may owe nothing because it has fewer than 3,000 tuition-paying students. Stanford says the tax drove its 2025 cuts and layoffs; it has booked a $1.1B deferred tax liability.",
                 "Sources: TaxProf Blog (Nov 21, 2026); Stanford Report (Jun 16, 2026); Stanford budget letter (Jun 26, 2025); Stanford Annual Financial Report, fiscal 2025. Yale shown without logo.")
    return page(body)

# ---------- 45: Stanford vs Harvard ----------
def c45():
    groups = [('Investment return', 'year to Jun 30, 2026', [('stanford', 31.7, '31.7%'), ('harvard', 27.1, '27.1%')], 35),
              ('Money invested', 'Jun 30, 2026', [('stanford', 61.5, '$61.5B'), ('harvard', 68.0, 'nearly $68B')], 75),
              ('Endowment tax per year', 'estimated, from fiscal 2027', [('stanford', 250, 'about $250M'), ('harvard', 300, 'about $300M')], 330)]
    top = 500; gh = 205
    lx, bx, bmax = 70, 330, 520
    el = []
    for gi, (n, sub, pair, vmax) in enumerate(groups):
        y = top + gi * gh
        el.append(f"<div style='position:absolute;left:{lx}px;top:{y}px;font-size:24px;font-weight:700;color:{INK}'>{n} <span style='font-size:18px;font-weight:500;color:{MUT}'>{sub}</span></div>")
        for j, (s, v, lab) in enumerate(pair):
            cy = y + 70 + j * 58
            star = gi == 0 and s == 'stanford'
            col = SIG if star else (NAVY if s == 'stanford' else STEEL)
            w = v / vmax * bmax
            el.append(f"<div style='position:absolute;left:{lx}px;top:{cy-22}px;width:{bx-lx-30}px;height:44px;display:flex;align-items:center'>{logo_img(s, 30, 220)}</div>"
                      f"<div style='position:absolute;left:{bx}px;top:{cy-17}px;width:{w:.1f}px;height:34px;border-radius:8px;background:{col}'></div>"
                      f"<div style='position:absolute;left:{bx+w+14:.1f}px;top:{cy-17}px;height:34px;display:flex;align-items:center;font-size:{26 if star else 22}px;font-weight:700;color:{SIG if star else INK}'>{lab}</div>")
        if gi:
            el.append(f"<div style='position:absolute;left:56px;right:56px;top:{y-24}px;border-top:1.5px solid {LINE}'></div>")
    body = head(KICK, T('Stanford', " beat Harvard's return in fiscal 2026. Harvard is still bigger."),
                "Stanford vs Harvard: investment return and money invested in the year to June 30, 2026, and each school's estimated yearly endowment tax from 2027.", title_size=60)
    body += ''.join(el)
    body += foot("Not quite like for like: Stanford's figures are for its Merged Pool, a broader pool that holds most of its endowment plus other money, and excludes some commercial real estate near campus. Harvard's are for its endowment. Returns are net of costs. Each bar pair has its own scale.",
                 "Sources: Stanford Report (Sep 24, 2026); Harvard figures via Universal Asset Owners and Higher Ed Dive (citing Harvard Magazine, Oct 2026); TaxProf Blog (Nov 21, 2026).")
    return page(body)

# ---------- 46: recap cover ----------
TITLES = ["Stanford's endowment made 31.7%, double the median college",
          "Stanford brings in twice as much from patient care as from students",
          "Stanford is as rich as Harvard per student. Princeton beats both.",
          "Stanford's endowment pays out $111K per student, 1.7x full tuition",
          "Counting hospitals, students bring in 4¢ of every Stanford dollar",
          "In 2025, one lab brought in most of Stanford's research growth",
          "Stanford's endowment tax will be almost twice its budget cut",
          "Stanford beat Harvard's return in fiscal 2026. Harvard is still bigger."]

def c46():
    rows = ''.join(f"<div style='display:flex;align-items:center;gap:40px;border-top:1.5px solid {LINE};height:118px'>"
                   f"<span style='font-family:Realm;font-weight:500;font-size:36px;color:{MUT};width:56px'>0{i+1}</span>"
                   f"<span style='font-family:Realm;font-weight:500;font-size:27px;line-height:1.18;color:{INK}'>{t}</span></div>"
                   for i, t in enumerate(TITLES))
    body = head('SERIES RECAP · DEC 24-31, 2026', T('Stanford', ' in eight charts'),
                "Our deep dive on Stanford: a 31.7% year for its investments, a university that earns more from patients than students, and a new tax bill.", deck_top=190)
    body += f"<div style='position:absolute;left:56px;right:56px;top:350px'>{rows}<div style='border-top:1.5px solid {LINE}'></div></div>"
    body += foot('', 'Every chart lists its own sources. Swipe for each one.')
    return page(body)

if __name__ == '__main__':
    which = sys.argv[1:] or ['40', '41', '42', '43', '44', '45', '46']
    names = {'40': '40-stanford-per-student', '41': '41-stanford-payout-per-student', '42': '42-stanford-dollar',
             '43': '43-stanford-research', '44': '44-stanford-endowment-tax', '45': '45-stanford-vs-harvard', '46': '46-recap-stanford-cover'}
    for w in which:
        out(globals()['c' + w](), f'out/{names[w]}.png'); print('ok', w)
