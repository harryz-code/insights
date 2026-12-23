"""DeepSeek deep dive, posts 47-53 and recap 54 (made Dec 23, 2026)."""
import sys, os
sys.path.insert(0, '/root/.claude/skills/synced/870128bb-bb62-452b-80db-4cf0df79ca71_d02992f8-1f33-4288-a9ab-ed78ce360f9c/napkin-insights/scripts')
from napkin import *
OPT['deepseek'] = 1.3; OPT['openai'] = 1.3; OPT['kimi'] = 0.62

KICK = 'AI · DEC 2026'
SVG = lambda g: f"<svg style='position:absolute;left:0;top:0' width='{W}' height='{H}'>{''.join(g)}</svg>"
TX = lambda x, y, s, size=18, fill=MUT, anchor='middle', weight=400: (
    f"<text x='{x:.1f}' y='{y:.1f}' text-anchor='{anchor}' font-size='{size}' font-weight='{weight}' fill='{fill}' font-family='GSans'>{s}</text>")

def div(x, y, html, extra=''):
    return f"<div style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;{extra}'>{html}</div>"

# ---------- 47: valuation path to the IPO target ----------
def c47():
    pts = [(3.5, 10, 'Talks', 'Apr', STEEL), (5.5, 52.6, 'Round 1', 'Jun', NAVY),
           (9.5, 90, 'Round 2', 'Oct', NAVY), (18.0, 250, 'IPO target', 'mid-2027', SIG)]
    x0, x1, y0, y1 = 140, 1000, 1110, 430
    t0, t1, vmax = 2.0, 19.5, 260
    X = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    Y = lambda v: y0 - v / vmax * (y0 - y1)
    g = []
    for v in (0, 50, 100, 150, 200, 250):
        g.append(f"<line x1='{x0}' x2='{x1}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='{LINE}' stroke-width='1.5'/>")
        g.append(TX(x0 - 14, Y(v) + 6, '$0' if v == 0 else f'${v}B', anchor='end'))
    for lab, t in (('Jan 2026', 0), ('Apr 2026', 3), ('Jul', 6), ('Oct', 9), ('Jan 2027', 12), ('Apr', 15), ('Jul', 18)):
        if t < t0: continue
        g.append(f"<line x1='{X(t):.1f}' x2='{X(t):.1f}' y1='{y0}' y2='{y0+8}' stroke='{INK}' stroke-width='1.5'/>")
        g.append(TX(X(t), y0 + 34, lab))
    # today marker
    tn = 11.75
    g.append(f"<line x1='{X(tn):.1f}' x2='{X(tn):.1f}' y1='{y1}' y2='{y0}' stroke='{MUT}' stroke-width='1.5' stroke-dasharray='5 6'/>")
    g.append(TX(X(tn) + 10, y1 + 18, 'Today', 16, MUT, 'start', 600))
    g.append(f"<line x1='{x0}' x2='{x1}' y1='{y0}' y2='{y0}' stroke='{INK}' stroke-width='2'/>")
    bw = 78
    for t, v, lab, when, col in pts:
        star = col == SIG
        g.append(f"<rect x='{X(t)-bw/2:.1f}' y='{Y(v):.1f}' width='{bw}' height='{y0-Y(v):.1f}' rx='6' fill='{col}'/>")
        vl = f'${v:g}B' if v != 250 else '~$250B'
        if v == 90: vl = '~$90B'
        g.append(TX(X(t), Y(v) - 46, vl, 34 if star else 26, SIG if star else INK, weight=700))
        g.append(TX(X(t), Y(v) - 18, f'{lab}, {when}', 17, MUT, weight=600))
    body = head(KICK, T('DeepSeek', ' wants to go public at almost 5x its June price'),
                "DeepSeek's valuation in funding talks, its two private rounds and its reported Shanghai IPO target, in US dollars, placed on a real time scale.", title_size=64)
    body += SVG(g) + LBL('VALUATION', x0 - 70, y1 - 52)
    body += foot("DeepSeek doesn't publish its valuation. June: 351bn yuan in filings by two investors. October: more than 600bn yuan, per people who spoke to Reuters. The IPO target, a filing by Feb 6 and a listing around mid-2027 are reported, not final. April's $10B was talks, not a closed round.",
                 "Sources: Reuters via The Next Web and StockAnalysis (Dec 10, 2026); The Information via Reuters (Apr 18, 2026).")
    return page(body)

# ---------- 48: vs US labs ----------
def c48():
    rows = [('anthropic', 'Market cap, Dec 21', 1984, '$1.98T', NAVY),
            ('openai', 'Price in its current round', 1250, '$1.25T', STEEL),
            ('deepseek', 'Reported IPO target', 250, '~$250B', SIG),
            ('deepseek', 'Latest round, October', 90, '~$90B', STEEL)]
    top, rh = 470, 150
    lx, lw = 64, 300
    bx, bmax = 380, 520
    sc = bmax / 2000
    el = [LBL('LATEST VALUATION', bx, top - 40),
          f"<div style='position:absolute;left:{bx}px;top:{top-8}px;height:{len(rows)*rh+10}px;border-left:2px solid {INK}'></div>"]
    for i, (s, sub, v, lab, col) in enumerate(rows):
        y = top + i * rh; cy = y + rh / 2; star = col == SIG
        el.append(div(lx, cy - 42, f"{logo_img(s, 34, 230)}<div style='margin-top:10px;font-size:18px;color:{MUT};font-weight:500'>{sub}</div>",
                      f'width:{lw}px'))
        w = max(v * sc, 6)
        el.append(div(bx, cy - 22, '', f'width:{w:.1f}px;height:44px;border-radius:8px;background:{col}'))
        el.append(div(bx + w + 16, cy - 22, lab, f"height:44px;display:flex;align-items:center;font-size:{34 if star else 26}px;font-weight:700;color:{SIG if star else INK}"))
    body = head(KICK, 'Even at $250B, ' + T('DeepSeek', ' would be worth an eighth of Anthropic'),
                "Latest valuations of three AI labs in US dollars, as of Dec 21, 2026: Anthropic's stock market value, OpenAI's price in its current funding round, and DeepSeek's latest round and IPO target.", title_size=64)
    body += ''.join(el)
    body += foot("Not quite like for like: Anthropic trades on Nasdaq, OpenAI's $1.25T is the price in a round still being filled ($11B of up to $20B closed in November), and DeepSeek's figures are reported by people familiar with its plans, not by the company.",
                 "Sources: CompaniesMarketCap (end of day Dec 21, 2026); Fortune (Dec 16, 2026); Reuters via The Next Web and StockAnalysis (Dec 10, 2026).")
    return page(body)

# ---------- 49: revenue run rate and the price rise ----------
def c49():
    pts = [(12.0, 0.012, '$12M', 'end of 2025'), (18.5, 0.45, '$450M', 'Jul'), (19.5, 0.5, '$500M', 'Aug'), (20.5, 1.0, '$1B', 'Sep')]
    x0, x1, y0, y1 = 150, 990, 1110, 470
    t0, t1, vmax = 11.5, 21.5, 1.1
    X = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    Y = lambda v: y0 - v / vmax * (y0 - y1)
    g = []
    for v, lab in ((0, '$0'), (0.25, '$250M'), (0.5, '$500M'), (0.75, '$750M'), (1.0, '$1B')):
        g.append(f"<line x1='{x0}' x2='{x1}' y1='{Y(v):.1f}' y2='{Y(v):.1f}' stroke='{LINE}' stroke-width='1.5'/>")
        g.append(TX(x0 - 14, Y(v) + 6, lab, anchor='end'))
    for lab, t in (('Jan 2026', 12), ('Apr', 15), ('Jul', 18), ('Oct', 21)):
        g.append(f"<line x1='{X(t):.1f}' x2='{X(t):.1f}' y1='{y0}' y2='{y0+8}' stroke='{INK}' stroke-width='1.5'/>")
        g.append(TX(X(t), y0 + 34, lab))
    g.append(f"<line x1='{x0}' x2='{x1}' y1='{y0}' y2='{y0}' stroke='{INK}' stroke-width='2'/>")
    # price change marker Aug 16
    tp = 19.0 + 15.5 / 31
    g.append(f"<line x1='{X(tp):.1f}' x2='{X(tp):.1f}' y1='{y1-20}' y2='{y0}' stroke='{INK}' stroke-width='1.5' stroke-dasharray='5 6'/>")
    g.append(TX(X(tp) - 12, y1 - 4, 'Aug 16: new API prices,', 18, INK, 'end', 600))
    g.append(TX(X(tp) - 12, y1 + 20, '2.3x to 4.5x higher', 18, INK, 'end', 600))
    (a, b, c, d) = pts
    g.append(f"<path d='M{X(a[0]):.1f},{Y(a[1]):.1f} L{X(b[0]):.1f},{Y(b[1]):.1f}' stroke='{NAVY}' stroke-width='4' stroke-dasharray='3 9' stroke-linecap='round' fill='none'/>")
    g.append(TX((X(a[0]) + X(b[0])) / 2 + 30, (Y(a[1]) + Y(b[1])) / 2 + 40, 'no estimates in between', 16, MUT, 'start'))
    g.append(f"<path d='M{X(b[0]):.1f},{Y(b[1]):.1f} L{X(c[0]):.1f},{Y(c[1]):.1f} L{X(d[0]):.1f},{Y(d[1]):.1f}' stroke='{NAVY}' stroke-width='5' fill='none' stroke-linejoin='round'/>")
    for i, (t, v, lab, when) in enumerate(pts):
        star = i == 3
        g.append(f"<circle cx='{X(t):.1f}' cy='{Y(v):.1f}' r='{10 if star else 7}' fill='{SIG if star else NAVY}' stroke='{BG}' stroke-width='3'/>")
        if i == 0:
            g.append(TX(X(t) + 60, Y(v) - 6, f'{lab}, {when}', 19, INK, 'start', 700))
        elif i == 3:
            g.append(TX(X(t) + 18, Y(v) + 52, f'{lab}', 34, SIG, 'start', 700))
            g.append(TX(X(t) + 18, Y(v) + 76, 'Sep', 17, MUT, 'start', 600))
        else:
            g.append(TX(X(t) + (-14 if i == 1 else 16), Y(v) + (-18 if i == 1 else 32), lab, 20, INK, 'end' if i == 1 else 'start', 700))
    body = head(KICK, T('DeepSeek', ' raised its prices. Its revenue pace doubled in a month.'),
                "DeepSeek's estimated annualized revenue run rate in US dollars, end of 2025 to September 2026, and the date its new API prices took effect.", title_size=62)
    body += SVG(g) + LBL('ANNUALIZED REVENUE RUN RATE', x0 - 80, y1 - 70)
    body += foot("DeepSeek doesn't publish revenue. Run rates are Sacra's estimates; The Information separately reported more than $1B in September, citing an investor meeting where Liang Wenfeng also said the price rise caused no customer churn. The new prices came with V4 Pro's general release, so price wasn't the only change. A run rate is a month's revenue times 12.",
                 "Sources: Sacra (DeepSeek profile, Oct 2026); The Information via 36Kr (Sep 28, 2026); DeepSeek API news (Aug 2026).")
    return page(body)

# ---------- 50: valuation per $1 of revenue ----------
def c50():
    rows = [('deepseek', 'At its IPO target', 250, '250x', SIG), ('deepseek', 'At its October round', 90, '90x', STEEL),
            ('anthropic', 'At its Dec 21 market cap', 44.8, '45x', NAVY)]
    top, rh = 520, 170
    lx, lw = 64, 300
    bx, bmax = 380, 520
    sc = bmax / 260
    el = [LBL('VALUATION ÷ ANNUALIZED REVENUE', bx, top - 40),
          f"<div style='position:absolute;left:{bx}px;top:{top-8}px;height:{len(rows)*rh+10}px;border-left:2px solid {INK}'></div>"]
    for i, (s, sub, v, lab, col) in enumerate(rows):
        y = top + i * rh; cy = y + rh / 2; star = col == SIG
        el.append(div(lx, cy - 42, f"{logo_img(s, 34, 230)}<div style='margin-top:10px;font-size:18px;color:{MUT};font-weight:500'>{sub}</div>", f'width:{lw}px'))
        w = v * sc
        el.append(div(bx, cy - 24, '', f'width:{w:.1f}px;height:48px;border-radius:8px;background:{col}'))
        el.append(div(bx + w + 16, cy - 24, lab, f"height:48px;display:flex;align-items:center;font-size:{36 if star else 28}px;font-weight:700;color:{SIG if star else INK}"))
    body = head(KICK, T('DeepSeek', "'s IPO target is 250x its sales. Anthropic trades at 45x."),
                "Valuation divided by annualized revenue: DeepSeek's estimated $1B run rate (September 2026) vs Anthropic's 2026 revenue pace ($33.2B in nine months).", title_size=62)
    body += ''.join(el)
    body += foot("DeepSeek: ~$250B IPO target and ~$90B October round, both reported by Reuters, over Sacra's $1B run-rate estimate. Anthropic: $1.98T market cap over $44.3B, its nine-month revenue from its S-1 scaled to a full year. DeepSeek's figure is one month times 12; Anthropic's is a nine-month average. Growth matters: DeepSeek's run rate doubled from August to September.",
                 "Sources: Reuters via The Next Web (Dec 10, 2026); Sacra (Oct 2026); CompaniesMarketCap (Dec 21, 2026); Fortune, citing Anthropic's S-1 (Dec 16, 2026).")
    return page(body)

# ---------- 51: cost of one task ----------
def c51():
    y0, hmax = 1080, 560
    sc = hmax / 2.75
    bars = [('anthropic', 'Claude Fable 5', 2.75, '$2.75', STEEL, 260), ('deepseek', 'DeepSeek V4 Flash', 0.02, '2¢', SIG, 640)]
    el = [f"<div style='position:absolute;left:120px;right:120px;top:{y0}px;border-top:2px solid {INK}'></div>",
          LBL('COST TO RUN ONE STANDARDIZED TASK', 120, y0 - hmax - 120)]
    bw = 200
    for s, name, v, lab, col, cx in bars:
        h = max(v * sc, 5); star = col == SIG
        el.append(div(cx - bw / 2, y0 - h, '', f'width:{bw}px;height:{h:.1f}px;border-radius:8px 8px 0 0;background:{col}'))
        el.append(div(cx - 150, y0 - h - 74, lab, f"width:300px;text-align:center;font-size:{64 if star else 48}px;font-family:Realm;font-weight:500;color:{SIG if star else INK}"))
        el.append(div(cx - 150, y0 + 22, f"<div style='display:flex;justify-content:center'>{logo_img(s, 32, 220)}</div><div style='margin-top:10px;text-align:center;font-size:19px;color:{MUT};font-weight:500'>{name}</div>", 'width:300px'))
    el.append(div(640 - 210, y0 - 300, "About 140x cheaper", f"width:420px;text-align:center;font-size:26px;font-weight:700;color:{INK}"))
    body = head(KICK, 'In July, the same AI task cost 2 cents on ' + T('DeepSeek', ', $2.75 on Claude'),
                "Artificial Analysis's cost to complete one standardized intelligence task with DeepSeek's V4 Flash model vs Anthropic's Claude Fable 5, July 2026.", title_size=58)
    body += ''.join(el)
    body += foot("Not like for like: Flash is DeepSeek's lower-priced model; its V4 Pro costs several times more. In mid-August DeepSeek raised its API prices 2.3x to 4.5x, so its cost per task is likely higher today. Flash (now V4.1) lists at $0.30 per million input tokens (cache miss) and $1.20 output, at peak hours.",
                 "Sources: Artificial Analysis via GuruFocus/Yahoo Finance (Jul 20, 2026); Sacra (Oct 2026); Kotak Neo (Dec 10, 2026); DeepSeek API pricing page (Dec 2026).")
    return page(body)

# ---------- 52: open-weight lag at release ----------
def c52():
    rows = [('amazon', 'Amazon Ergo', 'US', 175, STEEL), ('deepseek', 'DeepSeek-R1', 'China', 130, SIG),  # days
            ('kimi', 'Kimi K3', 'China', 95, STEEL), ('meta', 'Llama 3.1 405B', 'US', 71, STEEL),
            ('kimi', 'Kimi K3.1 Pro', 'China', 64, NAVY)]
    top, rh = 470, 128
    lx, lw = 64, 300
    bx, bmax = 380, 470
    sc = bmax / 180
    el = [LBL('MONTHS BEHIND THE BEST CLOSED MODEL AT RELEASE', bx, top - 40),
          f"<div style='position:absolute;left:{bx}px;top:{top-8}px;height:{len(rows)*rh+10}px;border-left:2px solid {INK}'></div>"]
    for i, (s, name, sub, v, col) in enumerate(rows):
        y = top + i * rh; cy = y + rh / 2; star = col == SIG
        el.append(div(lx, cy - 40, f"<div style='font-size:22px;font-weight:700;color:{INK};display:flex;align-items:center;gap:12px'>{name}</div>"
                      f"<div style='margin-top:6px;display:flex;align-items:center;gap:12px'>{logo_img(s, 24, 120)}<span style='font-size:17px;color:{MUT};font-weight:500'>{sub}</span></div>", f'width:{lw}px'))
        w = v * sc
        el.append(div(bx, cy - 22, '', f'width:{w:.1f}px;height:44px;border-radius:8px;background:{col}'))
        el.append(div(bx + w + 16, cy - 22, f'{v/30.44:.1f} months', f"height:44px;display:flex;align-items:center;font-size:{32 if star else 24}px;font-weight:700;color:{SIG if star else INK}"))
    body = head(KICK, T('DeepSeek', "'s R1 topped the App Store while four months behind"),
                "How long the best closed model had been ahead when each open-weight model's weights came out, in months, measured on Artificial Analysis's Progress Index.", title_size=62)
    body += ''.join(el)
    body += foot("Lag: time between a model's weights going public and the first day a public closed model matched its score, converted from days. R1 became the top free iPhone app in the US in January 2025, ahead of ChatGPT, while it trailed the best closed model. Ergo's weights came out Dec 1, 2026 and Kimi K3.1 Pro's on Nov 4, 2026. In April 2026 DeepSeek V4 Pro scored 52 on Artificial Analysis's index, behind two other Chinese open models (54).",
                 "Sources: Sebastian Raschka, How far behind are open-weight models (Dec 3, updated Dec 19, 2026), Artificial Analysis data; Artificial Analysis (Apr 30, 2026); Wikipedia, DeepSeek (chatbot).")
    return page(body)

# ---------- 53: US vs China money vs model quality ----------
def c53():
    y0, hmax = 1070, 480
    el = [f"<div style='position:absolute;left:70px;width:440px;top:{y0}px;border-top:2px solid {INK}'></div>",
          f"<div style='position:absolute;left:570px;width:440px;top:{y0}px;border-top:2px solid {INK}'></div>",
          LBL('PRIVATE AI INVESTMENT, 2025', 70, y0 - hmax - 130), LBL('TOP MODEL ARENA SCORE, MAR 2026', 570, y0 - hmax - 130)]
    panels = [(70, 285.88, [('United States', 285.88, '$285.9B', NAVY, ''), ('China', 12.41, '$12.4B', STEEL, '')], '23x more'),
              (570, 1600, [('United States', 1503, '1,503', NAVY, 'Claude Opus 4.6'), ('China', 1464, '1,464', SIG, 'ByteDance Dola-Seed-2.0-Preview')], '39 points apart')]
    bw = 150
    for px, vmax, bars, note in panels:
        sc = hmax / vmax
        for j, (name, v, lab, col, sub) in enumerate(bars):
            cx = px + 110 + j * 220; h = max(v * sc, 4); star = col == SIG
            el.append(div(cx - bw / 2, y0 - h, '', f'width:{bw}px;height:{h:.1f}px;border-radius:8px 8px 0 0;background:{col}'))
            el.append(div(cx - 110, y0 - h - 50, lab, f"width:220px;text-align:center;font-size:{34 if star else 30}px;font-weight:700;color:{SIG if star else INK}"))
            el.append(div(cx - 110, y0 + 18, f"<div style='font-size:21px;font-weight:700;color:{INK}'>{name}</div>" + (f"<div style='margin-top:4px;font-size:16px;color:{MUT};line-height:1.3'>{sub}</div>" if sub else ''), 'width:220px;text-align:center'))
        el.append(div(px, y0 - hmax - 96, note, f"width:440px;font-size:24px;font-weight:700;color:{INK}"))
    body = head(KICK, "The US had 23x China's private AI money, and a 39-point model lead",
                "Private AI investment in 2025 (US dollars) and the top score of each country's best model on the LMArena leaderboard, March 2026, from Stanford's AI Index.", title_size=56)
    body += ''.join(el)
    body += foot("Each panel has its own scale. Arena scores are crowd-voted head-to-head ratings: a 39-point lead means the US model wins about 56% of matchups. China's private total leaves out state guidance funds, so it understates spending. DeepSeek's October 2026 round alone, about $15B, was bigger than China's whole 2025 private total.",
                 "Sources: Stanford HAI, AI Index 2026; The Next Web (Apr 19, 2026); Reuters via StockAnalysis (Dec 10, 2026).")
    return page(body)

# ---------- 54: recap cover ----------
TITLES = ["DeepSeek wants to go public at almost 5x its June price",
          "Even at $250B, DeepSeek would be worth an eighth of Anthropic",
          "DeepSeek raised its prices. Its revenue pace doubled in a month.",
          "DeepSeek's IPO target is 250x its sales. Anthropic trades at 45x.",
          "In July, the same AI task cost 2 cents on DeepSeek, $2.75 on Claude",
          "DeepSeek's R1 topped the App Store while four months behind",
          "The US had 23x China's private AI money, and a 39-point model lead"]

def c54():
    rows = ''.join(f"<div style='display:flex;align-items:center;gap:40px;border-top:1.5px solid {LINE};height:118px'>"
                   f"<span style='font-family:Realm;font-weight:500;font-size:36px;color:{MUT};width:56px'>0{i+1}</span>"
                   f"<span style='font-family:Realm;font-weight:500;font-size:28px;line-height:1.18;color:{INK}'>{t}</span></div>"
                   for i, t in enumerate(TITLES))
    body = head('SERIES RECAP · AI · DEC 2026', T('DeepSeek', ' in seven charts'),
                "Our deep dive on DeepSeek: a reported $250B IPO target, a $1B revenue pace, a task that cost 2 cents in July, and a US vs China race that's closer than the money suggests.", deck_top=190)
    body += f"<div style='position:absolute;left:56px;right:56px;top:350px'>{rows}<div style='border-top:1.5px solid {LINE}'></div></div>"
    body += foot('', 'Every chart lists its own sources. Swipe for each one.')
    return page(body)

NAMES = {'47': '47-deepseek-ipo-target', '48': '48-deepseek-vs-us-labs', '49': '49-deepseek-revenue-run-rate',
         '50': '50-deepseek-price-to-sales', '51': '51-deepseek-cost-per-task', '52': '52-deepseek-r1-lag',
         '53': '53-us-china-money-vs-models', '54': '54-recap-deepseek-cover'}

if __name__ == '__main__':
    for w in sys.argv[1:] or list(NAMES):
        out(globals()['c' + w](), f'out/{NAMES[w]}.png'); print('ok', w)
