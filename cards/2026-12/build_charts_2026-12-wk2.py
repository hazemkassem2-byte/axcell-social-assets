"""Charts for the week 6-12 Dec 2026 (1080x1350, Axcell brand).

- 2026-12-07-ar-chart.png: S&P Global Egypt PMI, November 2026 (released 3 Dec 2026).
- 2026-12-09-en-chart.png: PwC, TransAct Middle East 2026 mid-year update (23 Jul 2026, LSEG data).

Reuses the helpers in ../2026-11/build_charts_2026-11-wk4.py (Pillow + libraqm for Arabic shaping).
Every plotted value is copied from the source (see Sources in the Content Calendar rows).
"""
import importlib.util
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("wk4", HERE.parent / "2026-11" / "build_charts_2026-11-wk4.py")
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)
W, H, M = k.W, k.H, k.M


def bars_axes(fig, rect):
    ax = fig.add_axes(rect)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(k.HLIGHT)
    ax.tick_params(length=0)
    ax.set_yticks([])
    return ax


def ar_chart():
    # S&P Global Egypt PMI, November 2026: PMI 46.4 (Oct 47.2); 24% of firms raised prices;
    # input cost inflation highest since July 2018.
    vals = [47.2, 46.4]
    img, d, y = k.frame("ar", "لوحة صاحب القرار",
                        "التكاليف بتزيد بأسرع وتيرة من 2018، والطلب بينكمش",
                        "مؤشر مديري المشتريات لمصر (القطاع الخاص غير النفطي). أقل من 50 = انكماش")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.06, 0.14, 0.50, 0.76])
    ax.bar(range(2), vals, color=[k.HMID, k.HRED], width=0.58)
    ax.axhline(50, color=k.HNAVY, lw=2, ls="--")
    ax.text(1.42, 51.2, "50 = no change", ha="right", fontproperties=k.INTER, fontsize=16, color=k.HNAVY, fontweight="bold")
    for i, v in enumerate(vals):
        ax.text(i, v - 6, f"{v:.1f}", ha="center", fontproperties=k.INTER, fontsize=26, color="white",
                fontweight="bold")
    ax.set_xticks(range(2))
    ax.set_xticklabels(["Oct 2026", "Nov 2026"], fontproperties=k.INTER, fontsize=17, color=k.HGREY)
    ax.set_ylim(0, 56)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 40
    ty = ch_top + int(ch_h * 0.18)
    d.text((tx, ty), "24%", font=k.pil_font("en", True, 120), fill=k.RED, anchor="ra")
    k.block(d, tx, ty + 150, "من الشركات رفعت أسعارها في نوفمبر", k.pil_font("ar", True, 34), 380, "ar", k.GREY, 50)
    k.block(d, tx, ty + 270, "وتضخم تكاليف المدخلات في أعلى مستوى من يوليو 2018", k.pil_font("ar", False, 26),
            380, "ar", k.GREY, 40)
    k.footer(img, d, "ar", "يعني إيه لصاحب الشركة؟",
             "قبل ما ترفع السعر على الكل، احسب لكل منتج الجنيه اللي يحمي ربح الوحدة.",
             "Source: S&P Global, Egypt PMI news release, November 2026 data (released 3 Dec 2026; "
             "panel of ~400 non-oil private firms, data collected 12-20 Nov 2026)")
    p = HERE / "2026-12-07-ar-chart.png"
    img.save(p)
    return p


def en_chart():
    # PwC TransAct Middle East 2026 mid-year update: corporate acquirers 167 deals, private equity ~105,
    # ~272 deals in H1 2026 (down ~8% y/y); >9 in 10 disclosed-value deals below US$100m.
    vals = [167, 105]
    img, d, y = k.frame("en", "INVESTOR LENS",
                        "Middle East M&A in H1 2026 was a mid-market game. Earn-outs are next.",
                        "Number of deals by buyer type, H1 2026 (PwC analysis of LSEG data)")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.06, 0.20, 0.50, 0.70])
    ax.bar(range(2), vals, color=[k.HNAVY, k.HRED], width=0.58)
    for i, s in enumerate(["167", "~105"]):
        ax.text(i, vals[i] + 5, s, ha="center", fontproperties=k.INTER, fontsize=24, color=k.HGREY, fontweight="bold")
    ax.set_xticks(range(2))
    ax.set_xticklabels(["Corporate buyers", "Private equity"], fontproperties=k.INTER, fontsize=16, color=k.HGREY)
    ax.set_ylim(0, 195)
    fig.text(0.06, 0.06, "Total ~272 deals, down ~8% year on year. Inbound and intra-regional deals only.",
             fontproperties=k.INTER, fontsize=12.5, color=k.HGREY)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 330
    ty = ch_top + int(ch_h * 0.16)
    d.text((tx, ty), "9 in 10+", font=k.pil_font("en", True, 76), fill=k.RED, anchor="la")
    k.block(d, tx, ty + 100, "disclosed-value deals were below US$100m", k.pil_font("en", True, 30), 300, "en",
            k.GREY, 40)
    k.block(d, tx, ty + 250, "PwC expects earn-outs and contingent consideration to bridge valuation gaps.",
            k.pil_font("en", False, 24), 300, "en", k.GREY, 32)
    k.footer(img, d, "en", "So what for owners",
             "If part of your price depends on future numbers, your monthly reporting becomes part of the price.",
             "Source: PwC, TransAct Middle East: 2026 mid-year update (23 Jul 2026), PwC analysis of LSEG data, "
             "H1 2026")
    p = HERE / "2026-12-09-en-chart.png"
    img.save(p)
    return p


if __name__ == "__main__":
    print(ar_chart())
    print(en_chart())
