"""Charts for the week 27 Dec 2026 - 2 Jan 2027 (1080x1350, Axcell brand).

- 2026-12-28-ar-chart.png: Central Bank of Egypt, MPC Press Release, 17 December 2026
  (real GDP growth Q2 2026 4.7%, Q3 2026 4.9%; annual headline inflation Nov 2026 14.3%).
- 2026-12-30-en-chart.png: MAGNiTT, MENA Venture Capital: The Q3 2026 Update (October 2026), free key takeaways
  (9M 2026 vs 9M 2025: funding -7%, deal activity -33%, MENA M&A -26%; Egypt 35% of regional M&A activity).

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


def mon_chart():
    vals = [4.7, 4.9, 14.3]
    img, d, y = k.frame("ar", "لوحة صاحب القرار",
                        "الأسعار زادت 14.3% في سنة. نمو مبيعاتك لازم يعدّيها عشان تكبر فعلًا",
                        "البنك المركزي المصري، بيان لجنة السياسة النقدية، 17 ديسمبر 2026")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.04, 0.20, 0.60, 0.72])
    ax.bar(range(3), vals, color=[k.HMID, k.HNAVY, k.HRED], width=0.6)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.4, f"{v:.1f}%", ha="center", fontproperties=k.INTER, fontsize=23, color=k.HGREY,
                fontweight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["Real GDP\ngrowth Q2 2026", "Real GDP\ngrowth Q3 2026", "Headline inflation\nNov 2026"],
                       fontproperties=k.INTER, fontsize=14, color=k.HGREY)
    ax.set_ylim(0, 17)
    fig.text(0.04, 0.03, "GDP: preliminary, year on year. Inflation: annual headline.",
             fontproperties=k.INTER, fontsize=12, color=k.HGREY)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 30
    ty = ch_top + int(ch_h * 0.10)
    d.text((tx, ty), "2.9x", font=k.pil_font("en", True, 104), fill=k.RED, anchor="ra")
    k.block(d, tx, ty + 135, "التضخم تقريبًا 3 أضعاف النمو الحقيقي", k.pil_font("ar", True, 31), 330, "ar",
            k.GREY, 46)
    k.block(d, tx, ty + 245, "14.3 مقسومة على 4.9", k.pil_font("ar", False, 28), 330, "ar", k.GREY, 40)
    k.footer(img, d, "ar", "يعني إيه لصاحب الشركة؟",
             "قارن كميات البيع في 2026 بكميات 2025. لو الكميات نزلت والإيراد طلع، اللي كبر هو الأسعار.",
             "Source: Central Bank of Egypt, MPC Press Release, 17 December 2026")
    p = HERE / "2026-12-28-ar-chart.png"
    img.save(p)
    return p


def wed_chart():
    vals = [-7, -33, -26]
    img, d, y = k.frame("en", "INVESTOR LENS",
                        "Fewer deals, almost the same money: MENA investors got pickier in 2026",
                        "MENA venture capital, 9M 2026 vs 9M 2025, year-on-year change")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0.05, 0.14, 0.60, 0.70])
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    ax.axhline(0, color=k.HGREY, linewidth=1.2)
    ax.tick_params(length=0)
    ax.set_yticks([])
    ax.bar(range(3), vals, color=[k.HNAVY, k.HRED, k.HMID], width=0.6)
    for i, v in enumerate(vals):
        ax.text(i, v - 2.2, f"{v}%", ha="center", va="top", fontproperties=k.INTER, fontsize=23, color=k.HGREY,
                fontweight="bold")
    ax.set_ylim(-42, 0)
    for i, s in enumerate(["Funding", "Deal activity", "M&A activity"]):
        ax.text(i, 1.2, s, ha="center", va="bottom", fontproperties=k.INTER, fontsize=15, color=k.HGREY)
    ax.set_xticks([])
    ax.set_ylim(-42, 6)
    fig.text(0.05, 0.03, "As published in MAGNiTT's free key takeaways.", fontproperties=k.INTER, fontsize=12.5,
             color=k.HGREY)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 300
    ty = ch_top + int(ch_h * 0.12)
    d.text((tx, ty), "35%", font=k.pil_font("en", True, 104), fill=k.RED, anchor="la")
    k.block(d, tx, ty + 130, "Egypt's share of MENA M&A activity in 9M 2026", k.pil_font("en", True, 28), 270,
            "en", k.GREY, 36)
    k.block(d, tx, ty + 260, "UAE + Saudi Arabia: 89% of regional funding", k.pil_font("en", False, 24), 270,
            "en", k.GREY, 32)
    k.footer(img, d, "en", "So what for owners",
             "Investors fund fewer, easier-to-trust files. Have 24 months of monthly accounts that tie to your audit.",
             "Source: MAGNiTT, MENA Venture Capital: The Q3 2026 Update, October 2026 (9M 2026 vs 9M 2025)")
    p = HERE / "2026-12-30-en-chart.png"
    img.save(p)
    return p


if __name__ == "__main__":
    print(mon_chart())
    print(wed_chart())
