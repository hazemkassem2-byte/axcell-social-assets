"""Build the Axcell Insight Brief, December 2026 (English).

Outputs (relative to this folder):
  axcell-insight-brief-2026-12-en.pdf   A4 portrait, 8 pages
  pages/en-01.png ... en-08.png         1080x1350 (A4 page centred on a 4:5 canvas)

Layout helpers are reused from ../2026-11/build_brief.py. Every number below was read on the cited
source page on 5 Dec 2026 (see SOURCES). Needs matplotlib, Pillow and static Inter instances in
/tmp/claude-0/fonts (made from brand/Inter.ttf with fontTools.varLib.instancer).
"""
import importlib.util
import io
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from PIL import Image

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("nov", HERE.parent / "2026-11" / "build_brief.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)

NAVY, RED, GREY, WHITE, MID, LIGHT, PALE = b.NAVY, b.RED, b.GREY, b.WHITE, b.MID, b.LIGHT, b.PALE
W_IN, H_IN, M, FP = b.W_IN, b.H_IN, b.M, b.FP
text, para, rect, logo, owner_box, tile = b.text, b.para, b.rect, b.logo, b.owner_box, b.tile
chart_axes, style_ticks = b.chart_axes, b.style_ticks
ACC = "Accessed 5 Dec 2026."


def page_frame(fig, n, kicker, headline, sub=None):
    rect(fig, 0, 0, W_IN, 0.46, NAVY)
    text(fig, M, 0.17, "AXCELL INSIGHT BRIEF  ·  DECEMBER 2026", "s", 8, WHITE)
    text(fig, W_IN - M, 0.17, f"{n:02d} / 08", "s", 8, WHITE, ha="right")
    rect(fig, M, 0.82, 0.5, 0.045, RED)
    text(fig, M, 0.98, kicker.upper(), "s", 9, RED)
    y = para(fig, M, 1.28, headline, W_IN - 2 * M, "b", 21, NAVY, lh=1.2)
    if sub:
        y = para(fig, M, y + 0.1, sub, W_IN - 2 * M, "r", 10.5, GREY, lh=1.45)
    return y


def footer(fig, source):
    b.footer(fig, source)


def bar_labels(ax, bars, vals, fmt, dy, color=GREY, fp="s", size=9):
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + dy, fmt(v), ha="center", fontproperties=FP[fp],
                fontsize=size, color=color)


# ---------- pages ----------
def p1_cover():
    fig = plt.figure(figsize=(W_IN, H_IN))
    fig.patch.set_facecolor(NAVY)
    logo(fig, b.LOGO_WHITE, M, 0.75, 2.1)
    rect(fig, M, 3.55, 0.7, 0.06, RED)
    text(fig, M, 3.85, "AXCELL INSIGHT BRIEF", "s", 13, WHITE)
    text(fig, M, 4.3, "December 2026", "b", 40, WHITE)
    para(fig, M, 5.25, "Costs up, demand down, money dearer: what the latest Egypt and MENA data means for "
         "an owner's pricing, cash and deal decisions as 2027 budgets are set.", 6.2, "r", 14, WHITE, lh=1.45)
    items = ["Egypt macro snapshot", "Demand, costs and pricing", "Cash: the price of a late customer",
             "Venture funding in MENA", "M&A and private equity: earn-outs are coming",
             "5 numbers to check this month", "Sources"]
    y = 7.0
    text(fig, M, y, "INSIDE", "s", 9, "#9FB3C8")
    for i, it in enumerate(items):
        text(fig, M, y + 0.35 + i * 0.3, f"{i + 2:02d}", "s", 10, "#9FB3C8")
        text(fig, M + 0.5, y + 0.35 + i * 0.3, it, "r", 10.5, WHITE)
    text(fig, M, H_IN - 1.25, "Hazem Kassem", "s", 11, WHITE)
    text(fig, M, H_IN - 1.0, "Managing Director, Axcell Financial Consulting  ·  25+ years as CFO", "r", 9, "#C9D4E0")
    text(fig, M, H_IN - 0.62, "Your CFO partner: Clear Decisions, Strong Growth.", "r", 9, "#C9D4E0")
    text(fig, W_IN - M, H_IN - 0.62, "axcellservice.com", "s", 9, WHITE, ha="right")
    return fig


# CBE, Headline and Core Inflation note, October 2026 (annual, %): September vs October 2026
INFL = [("Urban headline", 13.9, 12.7), ("Core", 14.1, 13.1), ("Food", 7.2, 7.1), ("Non-food", 18.0, 16.1)]


def p2_macro():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 2, "Egypt macro snapshot",
                   "Inflation eased to 12.7%. Bank money still costs 21%. The gap is the bar every borrowed pound must clear.")
    y += 0.25
    tw_ = (W_IN - 2 * M - 0.45) / 4
    tiles = [("21.0%", "CBE lending rate", "Overnight lending rate after the 100 bps hike of 29 Oct 2026. Deposit 20.0%."),
             ("12.7%", "Urban inflation", "Annual, October 2026, down from 13.9% in September. Core 13.1%."),
             ("54.01", "EGP per USD", "CBE official sell rate, 3 Dec 2026 (buy 53.87)."),
             ("46.4", "Egypt PMI", "November 2026, a five-month low, from 47.2 in October.")]
    for i, (bg, l, n) in enumerate(tiles):
        tile(fig, M + i * (tw_ + 0.15), y, tw_, 1.75, bg, l, n)
    y += 2.05
    text(fig, M, y, "Annual inflation by component, September vs October 2026, %", "s", 10, NAVY)
    text(fig, W_IN - M - 1.0, y, "■ Sep 2026", "s", 9, MID, ha="right")
    text(fig, W_IN - M, y, "■ Oct 2026", "s", 9, NAVY, ha="right")
    ax = chart_axes(fig, M + 0.1, y + 0.4, W_IN - 2 * M - 0.2, 3.2)
    xs = list(range(len(INFL)))
    w = 0.36
    b1 = ax.bar([x - w / 2 for x in xs], [r[1] for r in INFL], width=w, color=MID)
    b2 = ax.bar([x + w / 2 for x in xs], [r[2] for r in INFL], width=w, color=NAVY)
    bar_labels(ax, b1, [r[1] for r in INFL], lambda v: f"{v:.1f}", 0.4, GREY, "r", 8.5)
    bar_labels(ax, b2, [r[2] for r in INFL], lambda v: f"{v:.1f}", 0.4, NAVY, "s", 8.5)
    ax.set_xticks(xs)
    ax.set_xticklabels([r[0] for r in INFL])
    ax.set_ylim(0, 21)
    ax.yaxis.grid(True, color=LIGHT, lw=0.6)
    ax.set_axisbelow(True)
    style_ticks(ax, 9)
    y += 3.9
    owner_box(fig, y, "What this means for owners",
              "The CBE lending rate (21.0%) minus urban inflation (12.7%) leaves 8.3 points of real cost before any "
              "bank margin. The CBE says the October fall was mainly a favourable base effect, and S&P Global's "
              "November survey shows input costs rising at the fastest pace since July 2018. Budget 2027 on costs "
              "that keep rising, not on the October headline.")
    footer(fig, "Central Bank of Egypt: MPC press release 29 Oct 2026; Headline and Core Inflation note, October 2026; "
                "CBE Exchange Rates, 3 Dec 2026. S&P Global Egypt PMI, 3 Dec 2026. " + ACC)
    return fig


def p3_pricing():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 3, "Demand, costs and pricing",
                   "Costs are rising at the fastest pace since 2018 while customers hold back. Reprice by product.")
    y += 0.2
    y = para(fig, M, y, "What about 400 Egyptian non-oil private firms told S&P Global in November 2026 "
             "(data collected 12-20 Nov):", W_IN - 2 * M, "s", 10.5, NAVY)
    pts = ["PMI fell to 46.4 from 47.2, a five-month low; new orders fell at the second-sharpest rate in almost four years.",
           "Input cost inflation reached its highest level since July 2018 (metals, oil, foodstuff, exchange rate, energy, freight).",
           "24% of firms raised their selling prices; output price inflation hit a six-month high.",
           "Some customers withheld spending because of higher or uncertain prices; employment fell for a second month."]
    y += 0.08
    for p in pts:
        rect(fig, M, y + 0.07, 0.06, 0.06, RED)
        y = para(fig, M + 0.22, y, p, W_IN - 2 * M - 0.22, "r", 10, GREY) + 0.06
    y += 0.25
    text(fig, M, y, "Example: unit cost rises 5%. Profit per unit at each price", "s", 10, NAVY)
    text(fig, M, y + 0.22, "Illustrative only. Assumptions: price 100, cost 80 (profit 20, margin 20%); cost rises 5% to 84.",
         "r", 8, MID)
    ax = chart_axes(fig, M + 0.1, y + 0.6, W_IN - 2 * M - 0.2, 2.5)
    labels = ["Before:\nprice 100", "Price held\nat 100", "Price 104\n(keeps profit 20)", "Price 105\n(keeps margin 20%)"]
    vals = [20, 16, 20, 21]   # 100-80, 100-84, 104-84, 105-84
    bars = ax.bar(labels, vals, color=[MID, RED, NAVY, NAVY], width=0.55)
    bar_labels(ax, bars, vals, lambda v: f"{v}", 0.5)
    ax.set_ylim(0, 25)
    ax.set_yticks([0, 5, 10, 15, 20, 25])
    ax.yaxis.grid(True, color=LIGHT, lw=0.6)
    ax.set_axisbelow(True)
    style_ticks(ax)
    y += 3.6
    owner_box(fig, y, "What this means for owners",
              "Holding price loses 20% of unit profit (20 to 16). Protecting the profit per unit needs +4%; protecting "
              "the margin needs +5%. In a weak market that one point can decide whether a customer buys now or waits. "
              "Re-cost each product, raise first where customers have no close substitute, and protect the pound of "
              "profit before the percentage.")
    footer(fig, "S&P Global Egypt PMI news release, 3 Dec 2026 (panel of around 400 firms). Example computed by Axcell. " + ACC)
    return fig


DAYS = [30, 60, 90]
COST = [round(1_000_000 * 0.24 * d / 365) for d in DAYS]   # 19,726 / 39,452 / 59,178


def p4_cash():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 4, "Cash: the price of a late customer",
                   "At today's rates, every extra 30 days of credit on EGP 1m costs about EGP 20k.",
                   "Year-end is when large customers stretch terms. Before you agree, price the days.")
    y += 0.3
    text(fig, M, y, "Financing cost of extra credit days on a EGP 1,000,000 invoice, EGP", "s", 10, NAVY)
    para(fig, M, y + 0.22, "Illustrative. Assumption: 24% a year overdraft cost (CBE lending rate 21.0% plus an assumed "
         "3-point bank margin; not a quoted rate). Simple interest, 365 days.", W_IN - 2 * M, "r", 8, MID, lh=1.35)
    ax = chart_axes(fig, M + 0.1, y + 0.75, W_IN - 2 * M - 0.2, 3.0)
    bars = ax.bar([f"+{d} days" for d in DAYS], COST, color=[MID, NAVY, RED], width=0.5)
    bar_labels(ax, bars, COST, lambda v: f"{v:,.0f}", 900)
    ax.set_ylim(0, 70000)
    ax.set_yticks([0, 20000, 40000, 60000])
    ax.set_yticklabels(["0", "20k", "40k", "60k"])
    ax.yaxis.grid(True, color=LIGHT, lw=0.6)
    ax.set_axisbelow(True)
    style_ticks(ax, 9)
    y += 4.2
    y = para(fig, M, y, "On a 10% margin, EGP 1m of sales earns EGP 100,000. Sixty extra days at 24% costs EGP 39,452, "
             "or 39% of that profit. The S&P Global November survey also reports weaker demand, so the customer asking "
             "for longer terms may be the one whose own sales are slowing.", W_IN - 2 * M, "r", 10.5, GREY)
    y += 0.2
    owner_box(fig, y, "What this means for owners",
              "Treat extra credit days as a loan with a price. If you can't raise the price, trade the days for "
              "something: a deposit, staged payments, or a smaller volume discount. And watch your days of "
              "receivables every month: at a 21% policy rate, each day you collect sooner is borrowing you avoid.")
    footer(fig, "Central Bank of Egypt, MPC press release 29 Oct 2026 (overnight lending rate 21.0%); S&P Global Egypt PMI, "
                "3 Dec 2026. Example and the 3-point margin are Axcell assumptions. " + ACC)
    return fig


def p5_vc():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 5, "Venture funding in MENA",
                   "MENA startups raised $1.1bn in September and $40m in October. One quiet month can close a window.")
    y += 0.25
    tw_ = (W_IN - 2 * M - 0.45) / 4
    tiles = [("$40m", "MENA, Oct 2026", "Raised by 32 startups; down 96% month on month."),
             ("-56%", "Deal count", "From 73 deals in September to 32 in October."),
             ("~70%", "Three deals", "Three Saudi fintech deals ($762.5m) made up nearly 70% of September."),
             ("$1.7m", "Egypt, Oct 2026", "Six deals, vs $49.2m raised by seven startups in September.")]
    for i, (bg, l, n) in enumerate(tiles):
        tile(fig, M + i * (tw_ + 0.15), y, tw_, 1.75, bg, l, n)
    y += 2.05
    text(fig, M, y, "Total raised by MENA startups in the month, US$ million", "s", 10, NAVY)
    ax = chart_axes(fig, M + 0.1, y + 0.4, W_IN - 2 * M - 0.2, 3.0)
    vals = [784.9, 1100, 40]
    bars = ax.bar(["Oct 2025", "Sep 2026", "Oct 2026"], vals, color=[MID, NAVY, RED], width=0.5)
    for bar, s, v in zip(bars, ["$784.9m", "$1.1bn", "$40m"], vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 20, s, ha="center", fontproperties=FP["s"], fontsize=9.5, color=GREY)
    ax.set_ylim(0, 1250)
    ax.set_yticks([0, 400, 800, 1200])
    ax.yaxis.grid(True, color=LIGHT, lw=0.6)
    ax.set_axisbelow(True)
    style_ticks(ax, 9)
    y += 3.7
    y = para(fig, M, y, "Wamda notes that September was inflated by a few unusually large transactions, including debt "
             "financing, and that October had no megadeals or later-stage rounds. The counts cover disclosed rounds only.",
             W_IN - 2 * M, "r", 10, GREY)
    y += 0.2
    owner_box(fig, y, "What this means for owners",
              "Headline totals swing on two or three deals; the deal count is the better signal for an SME. When "
              "money is selective, investors pick the companies that are easiest to underwrite: monthly accounts on "
              "time, a clear revenue base and a data room ready before the first call.")
    footer(fig, "Wamda with Digital Digest, 'MENA startup funding plunges 96% to $40 million in October 2026 as megadeals dry up', "
                "9 Nov 2026 (wamda.com). " + ACC)
    return fig


def p6_ma():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 6, "M&A and private equity",
                   "Middle East deals in H1 2026: smaller, regional, and more often paid partly later.",
                   "PwC TransAct Middle East 2026 mid-year update, PwC analysis of LSEG data (inbound cross-border and "
                   "intra-regional deals; outbound excluded).")
    y += 0.25
    tw_ = (W_IN - 2 * M - 0.45) / 4
    tiles = [("~272", "Deals, H1 2026", "Down roughly 8% year on year. Q1: 148 deals vs 146 a year earlier."),
             ("9 in 10+", "Below US$100m", "Share of disclosed-value deals under US$100 million."),
             ("-19%", "Inbound cross-border", "Fall in inbound deals; intra-regional dealmaking edged up 2%."),
             ("~105", "Private equity deals", "Concentrated in the lower and mid-market. Corporates: 167.")]
    for i, (bg, l, n) in enumerate(tiles):
        tile(fig, M + i * (tw_ + 0.15), y, tw_, 1.75, bg, l, n)
    y += 2.05
    text(fig, M, y, "Number of deals by buyer type, H1 2026", "s", 10, NAVY)
    ax = chart_axes(fig, M + 0.1, y + 0.4, (W_IN - 2 * M) * 0.48, 2.7)
    bars = ax.bar(["Corporate", "Private equity"], [167, 105], color=[NAVY, RED], width=0.5)
    for bar, s, v in zip(bars, ["167", "~105"], [167, 105]):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 4, s, ha="center", fontproperties=FP["s"], fontsize=10, color=GREY)
    ax.set_ylim(0, 195)
    ax.set_yticks([0, 50, 100, 150])
    ax.yaxis.grid(True, color=LIGHT, lw=0.6)
    ax.set_axisbelow(True)
    style_ticks(ax, 9)
    x2 = M + (W_IN - 2 * M) * 0.56
    w2 = W_IN - M - x2
    text(fig, x2, y + 0.45, "PWC ON WHAT COMES NEXT", "s", 8, RED)
    yy = para(fig, x2, y + 0.7, "\"Earn-outs and contingent consideration are expected to play a larger role in bridging "
              "valuation gaps, supported by top-up diligence on trading performance.\"", w2, "r", 9.5, GREY)
    para(fig, x2, yy + 0.12, "Earn-out: part of the price is paid after closing, only if the business hits agreed "
         "targets such as revenue or EBITDA.", w2, "s", 9.5, NAVY)
    y += 3.4
    owner_box(fig, y, "What this means for owners: an earn-out readiness test",
              "1) Can you close the month and report EBITDA within 10 working days?  2) Would that EBITDA survive an "
              "outside accountant without adjustments (owner pay, related-party rent, one-off income)?  3) Is the EBITDA "
              "definition in the term sheet the same as in your management accounts? Three yeses mean you negotiate "
              "the earn-out. Anything less, you argue about it later. (Axcell practitioner view.)")
    footer(fig, "PwC, TransAct Middle East: Holding course in the crosswinds, 2026 mid-year update, 23 Jul 2026 (pwc.com/m1). "
                "Readiness test is Axcell's view. " + ACC)
    return fig


FIVE = [
    ("Your real cost of borrowing", "Your loan rate minus inflation. At the CBE's 21.0% lending rate and 12.7% inflation, the floor is 8.3 points.",
     "A project funded with debt has to beat this after inflation before it adds value."),
    ("Your unit cost vs your price, by product", "Cost per unit today vs three months ago, for your top ten products.",
     "PMI firms report the fastest input-cost rise since July 2018. Reprice where the pound of profit is leaking."),
    ("Your days of receivables", "Receivables divided by the month's sales, times 30, every month.",
     "Extra 60 days on EGP 1m at an assumed 24% costs about EGP 39k."),
    ("Your lowest-cash week", "The week in the next 13 when cash is lowest, from a weekly cash forecast.",
     "Year-end salaries, supplier advances and slow payers meet in the same weeks."),
    ("Your EBITDA, tested", "Monthly EBITDA with every owner, related-party and one-off item listed separately.",
     "If a buyer or investor offers an earn-out, this is the number the price will hang on."),
]


def p7_five():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 7, "Your checklist for this month", "5 numbers every owner should check this month")
    y += 0.3
    for i, (t, how, why) in enumerate(FIVE):
        text(fig, M, y, f"{i + 1}", "b", 30, RED if i == 0 else NAVY)
        y0 = y + 0.02
        text(fig, M + 0.62, y0, t, "b", 13, NAVY)
        y1 = para(fig, M + 0.62, y0 + 0.32, how, W_IN - 2 * M - 0.62, "r", 10, GREY)
        y1 = para(fig, M + 0.62, y1 + 0.03, why, W_IN - 2 * M - 0.62, "s", 10, NAVY)
        y = y1 + 0.22
        if i < len(FIVE) - 1:
            rect(fig, M + 0.62, y - 0.1, W_IN - 2 * M - 0.62, 0.01, LIGHT)
            y += 0.08
    y += 0.1
    owner_box(fig, y, "Want a second pair of eyes?",
              "If any of these five numbers surprises you, or you can't get it from your accounts within a day, "
              "that is the first thing to fix. Message Hazem Kassem on LinkedIn or write to info@axcellservice.com.")
    footer(fig, "Central Bank of Egypt (rates 29 Oct 2026; CPI Oct 2026); S&P Global Egypt PMI, 3 Dec 2026; PwC TransAct Middle "
                "East 2026 mid-year update. Ratios, rules and the 24% assumption are Axcell's practitioner view. " + ACC)
    return fig


SOURCES = [
    ("Central Bank of Egypt", "MPC Press Release 29 October 2026 (rates +100 bps; deposit 20.0%, lending 21.0%, main operation "
     "20.5%); MPC Decisions page (effective 1 Nov 2026)",
     "cbe.org.eg/en/news-publications/news/2026/10/29/13/08/mpc-press-release-29-october-2026"),
    ("Central Bank of Egypt", "CPI Press Release October 2026 and 'Headline and Core Inflation: October 2026' note (urban headline "
     "12.7% vs 13.9%; core 13.1% vs 14.1%; food 7.1% vs 7.2%; non-food 16.1% vs 18.0%)",
     "cbe.org.eg/-/media/project/cbe/listing/publication/2026/october/inf_oct-2026-en.pdf"),
    ("Central Bank of Egypt", "CBE Exchange Rates, rates for 3 Dec 2026 (USD buy 53.8681, sell 54.0063)",
     "cbe.org.eg/en/economic-research/statistics/cbe-exchange-rates"),
    ("S&P Global", "S&P Global Egypt PMI news release, 3 December 2026 (November data: PMI 46.4 vs 47.2; input costs highest since "
     "July 2018; 24% of firms raised prices; ~400 firms; data collected 12-20 Nov 2026)",
     "pmi.spglobal.com/Public/Home/PressRelease/27e9cdc7f6b643cbaaeb7d89367ed7e1"),
    ("Wamda with Digital Digest", "MENA startup funding plunges 96% to $40 million in October 2026 as megadeals dry up (9 Nov 2026)",
     "wamda.com/en/2026/11/mena-startup-funding-plunges-96-40-million-october-2026-megadeals-dry"),
    ("PwC Middle East", "TransAct Middle East: Holding course in the crosswinds, 2026 mid-year update (23 Jul 2026), PwC analysis "
     "of LSEG data", "pwc.com/m1/en/publications/transact-middle-east-2026-update.html"),
]


def p8_sources():
    fig = plt.figure(figsize=(W_IN, H_IN))
    y = page_frame(fig, 8, "Sources and notes", "Every figure, where it came from",
                   "All sources opened on 5 December 2026. Figures are as published; '~' marks figures the source gives "
                   "as approximate.")
    y += 0.3
    for pub, title, url in SOURCES:
        text(fig, M, y, pub.upper(), "s", 7.5, RED)
        y = para(fig, M, y + 0.2, title, W_IN - 2 * M, "r", 9, GREY, lh=1.35)
        y = para(fig, M, y + 0.01, url, W_IN - 2 * M, "r", 7.5, MID, lh=1.3) + 0.16
    y += 0.05
    owner_box(fig, y, "Notes",
              "Pages 3 and 4 use illustrative examples with their assumptions stated; the 24% overdraft cost is an "
              "assumption (CBE lending rate plus 3 points), not a quoted bank rate. PwC deal counts exclude outbound "
              "deals; Wamda counts disclosed rounds only. The earn-out test and checklist are Axcell's practitioner "
              "view. This brief is general information, not investment advice.")
    footer(fig, "Compiled by Axcell Financial Consulting, December 2026.")
    return fig


PAGES = [p1_cover, p2_macro, p3_pricing, p4_cash, p5_vc, p6_ma, p7_five, p8_sources]


def main():
    out_pdf = HERE / "axcell-insight-brief-2026-12-en.pdf"
    (HERE / "pages").mkdir(exist_ok=True)
    with PdfPages(out_pdf) as pdf:
        info = pdf.infodict()
        info["Title"] = "Axcell Insight Brief, December 2026"
        info["Author"] = "Axcell Financial Consulting"
        for i, fn in enumerate(PAGES, 1):
            fig = fn()
            pdf.savefig(fig)
            buf = io.BytesIO()
            fig.savefig(buf, format="png", dpi=2 * 1350 / H_IN)
            plt.close(fig)
            im = Image.open(buf).convert("RGB")
            im = im.resize((round(1350 * W_IN / H_IN), 1350), Image.LANCZOS)
            canvas = Image.new("RGB", (1080, 1350), NAVY if i == 1 else WHITE)
            canvas.paste(im, ((1080 - im.width) // 2, 0))
            if i > 1:
                band = round(0.46 / H_IN * 1350)
                side = (1080 - im.width) // 2 + 1
                canvas.paste(Image.new("RGB", (side, band), NAVY), (0, 0))
                canvas.paste(Image.new("RGB", (side, band), NAVY), (1080 - side, 0))
            canvas.save(HERE / "pages" / f"en-{i:02d}.png", optimize=True)
    print(out_pdf)


if __name__ == "__main__":
    main()
