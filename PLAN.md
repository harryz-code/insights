# napkin insights. — series plan

**Cadence:** 2 charts a day (7:30am and 6:30pm ET) from Dec 7 to Dec 21, 2026, to fill the profile. From Dec 22: 1 a day at 7:30am ET.
Same chart on X, Instagram and Threads. Each series has one **star**; 7 posts is the baseline, a series can run longer or shorter. Each series starts in the slot after the previous one ends.
Series recap: after each series' last chart, a recap carousel + short video at 12:30pm ET the same day (Anthropic recap: Dec 11). Series length follows the story: research deep, use as many charts as the data deserves (7 is a baseline).
Runs: Sunday and Wednesday mornings (Shanghai). Each run fills the next ~7 open slots as Buffer drafts and waits for Harry's OK before scheduling. Buffer free plan: max 10 scheduled per channel, so later posts wait as dated drafts.

## Harry's picks (edit this section; the weekly run reads it first)
1. **Anthropic**: Dec 6 to Dec 11 am, 10 posts, all scheduled. Recap (cover + 7 charts, 8 slides; video on X) Dec 11, 12:30pm ET: drafted Dec 9.
2. **Harvard**: Dec 11 pm to Dec 14 pm (7 slots). vs 8 schools (Dec 11 pm) and vs companies (Dec 12 am) scheduled; endowment returns draft Dec 12 pm; posts 4-7 drafted Dec 9 (money flow, donor share, private equity shift, endowment tax). Recap drafted for Dec 15, 12:30pm ET (after the last chart).
3. **Nvidia**: Dec 15 am to Dec 18 am. All 7 posts + recap drafted (Dec 9 and Dec 13 runs). Recap Dec 18, 12:30pm ET (carousel on IG/Threads, 25s video on X).
4. **SpaceX**: Dec 18 pm to Dec 21 pm. Drafted: AI vs Starlink (moved to Dec 18 pm), launches per month (Dec 19 am), Q3 income flow (Dec 19 pm), AI capex vs revenue (Dec 20 am). Still to make (Wednesday run): Dec 20 pm, Dec 21 am, Dec 21 pm, and the SpaceX recap (Dec 22, 12:30pm ET, since the series ends with a 6:30pm post). Avoid another segment-revenue chart; ideas: $1T club price-to-sales (55.9x on Dec 5), Starlink subscribers and ARPU (13.6M at $69/month vs 7.2M at $83 a year earlier: check the 13), SpaceX vs Tesla after merger talks ended, launch mass share vs China.
5. **Stanford**: Dec 22 to Dec 28 (back to 1 a day).
- After that: research picks the star (what's hot), unless a pick is added here.
- Ideas / requests:
  - Use the proven formats often (skill reference proven-formats.md): income-statement flows, $1T club rankings, sector then-vs-now, valuation rankings, market-cap bubbles.

## Log
| Dates (ET) | Star | Posts | Status |
|---|---|---|---|
| Dec 6-11 | Anthropic | IPO record; worth more than 17 SaaS companies; run-rate revenue; enterprise LLM API share; revenue vs compute; the $80.7B loss; valuation 27x; Q3 cost flow (58 cents to compute); $1T club net income; $1T club price-to-sales | scheduled |
| Dec 11 12:30pm | Anthropic recap | cover + 7 charts carousel (IG, Threads); 25s video (X; TikTok/Shorts by hand) | drafted, awaiting Harry |
| Dec 11-14 | Harvard | vs 8 schools; vs companies; endowment returns; money flow (39 cents from the endowment); donor share 28% to 48%; private equity 16% to 46%; endowment tax $300M vs $265M College aid | 2 scheduled, 5 drafted, awaiting Harry |
| Dec 15 12:30pm | Harvard recap | cover + 7 charts carousel; 25s video | drafted, awaiting Harry |
| Dec 15-18 | Nvidia | profit +105% vs stock -45%; Q3 flow (56 cents of every $1); chip bubbles (Nvidia > Samsung+Micron+AMD+SK hynix); $2.7T lost since Oct 5 > TSMC or Tesla (Dec 16 pm); up 8.4x since ChatGPT, Micron/SK hynix 15x+ (Dec 17 am); data centers 93 cents of every $1 of sales, 28x (Dec 17 pm); expected profit per $100 of stock $7.46 vs S&P 500 $5.71 (Dec 18 am) | 7 drafted, awaiting Harry |
| Dec 18 12:30pm | Nvidia recap | cover + 7 charts carousel; 25s video (X; TikTok/Shorts by hand) | drafted Dec 13, awaiting Harry |
| Dec 18-21 | SpaceX | AI vs Starlink (Dec 18 pm); launches per month 14.2 to 12.0, first slowdown (Dec 19 am); Q3 flow, $1.61B of $4.40B profit from outside operations (Dec 19 pm); AI unit $2.18 capex per $1 of revenue (Dec 20 am); +3 | 4 drafted, awaiting Harry; 3 + recap to make |
| Dec 22-28 | Stanford | | planned |

## Learnings
- Reviewer caught "13 other software companies" in an approved chart: check every title, deck, label and caption for 13.
- Day names: Dec 6, 2026 is a Sunday. Compute weekdays, don't assume.
- Valuation growth isn't investor return (dilution): say so if a chart could be read that way.
- Buffer's free plan allows 10 scheduled posts per channel: keep later posts as drafts and schedule them as earlier ones go out.
- Reference creators' charts had errors (a Sankey that didn't add up, an unconfirmable forward P/E, a mismatched net income): rebuild from primary sources, never copy figures.
- Forward P/E breaks for companies with near-zero expected earnings; use price-to-sales and say why.
- Lead with the honest framing: "lost $121B, 90% of it on paper", not just "lost $121B".
- Dec 7: switched to 2 a day for two weeks so the profile fills faster (Harry's call); second slot 6:30pm ET.
- Dec 9 run: Buffer upload_asset needs extra connector permission; create_post accepts {image: {url}} and {video: {url}} directly, so use raw GitHub URLs.
- Recap timing: when a series ends with a 6:30pm post, a 12:30pm recap the same day would publish before the last chart. Put it at 12:30pm the next day.
- Reviewer catch: "Tax $13.7B" broke the 13 rule. Check dollar labels and axis ticks for 13, not only counts.
- Fast-moving prices (Nvidia fell about 45% from Oct 6 to Dec 8): date every market cap and re-check it the day before posting.
- Cloud runs can't reach Wikimedia from the shell and have no browser: ASML and CXMT logos went in as text. Add them to the skill's logo set when a browser run is available.
- Harvard's financial overview has a philanthropy-share series (1995-2026) and HMC letters print asset-mix tables: good primary data for any endowment star.
- Dec 13 run: Instagram lost its Buffer authorization around Dec 9 pm; six IG posts failed (Dec 9 pm to Dec 12 am). X and Threads were fine. Check for error status first in every run and tell Harry right away.
- Dec 13 run: the Dec 9 drafts were never approved, so Dec 11 recap and Dec 12 pm posts missed their slots. When Harry hasn't answered, the next run should flag the first slot at risk in its opening message.
- The 13 rule bites on real numbers: Nvidia's forward P/E was 13.4x and SpaceX had 136 launches (113 in nine months). Reframe instead of fudging: expected profit per $100 of stock (100 / P/E), launches per month.
- CompaniesMarketCap's semiconductor P/E page looked stale (Nvidia 25.7x vs about 13.5x implied by market cap / trailing net income). Compute ratios from market cap and filings, or use a dated consensus source.
- Record-close conflict: Crowdfund Insider says Nvidia's record close was $238.90 on Oct 5; the Dec 9 run used $239.24 on Oct 6 (Crypto Briefing). Say "early-October record" when precision doesn't matter.
- gilbarbara/logos has Samsung, Micron, AMD and Intel (added this run); no TI, Applied Materials, Lam or KLA. Tesla's lockup has unreadable small text at phone size: use an icon + wordmark version when a browser run is available.
- Picking companies by today's size flatters "since X" growth charts (survivorship): say so in the footnote.
