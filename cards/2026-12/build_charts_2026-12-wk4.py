"""Charts for the week 20-26 Dec 2026 (1080x1350, Axcell brand).

- 2026-12-21-ar-chart.png: Central Bank of Egypt, MPC Press Release, 17 December 2026.
- 2026-12-26-ar-chart.png: Saudi Vision 2030 Annual Report 2025 (SME count 2016 vs 2025),
  side figure from Monsha'at via SPA, 16 Dec 2026 (1.83m SMEs end Q3 2026, +10.1% y/y).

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
    # CBE MPC press release 17 Dec 2026: overnight deposit 20.0%, overnight lending 21.0%;
    # annual headline inflation Nov 2026 14.3%; target 7% (+/-2pp) on average in Q4 2027.
    vals = [21.0, 20.0, 14.3, 7.0]
    img, d, y = k.frame("ar", "لوحة صاحب القرار",
                        "الفايدة ثابتة عند 20% والتضخم 14.3%: الفلوس لسه غالية في 2027",
                        "قرار لجنة السياسة النقدية للبنك المركزي المصري، 17 ديسمبر 2026")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.04, 0.20, 0.62, 0.72])
    ax.bar(range(4), vals, color=[k.HNAVY, k.HRED, k.HMID, k.HLIGHT], width=0.62)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.6, f"{v:.1f}%", ha="center", fontproperties=k.INTER, fontsize=22, color=k.HGREY,
                fontweight="bold")
    ax.set_xticks(range(4))
    ax.set_xticklabels(["Overnight\nlending", "Overnight\ndeposit", "Inflation\nNov 2026",
                        "Target\nQ4 2027"], fontproperties=k.INTER, fontsize=14, color=k.HGREY)
    ax.set_ylim(0, 25)
    fig.text(0.04, 0.03, "Inflation: annual headline. Target: 7% (+/-2 pp) on average in Q4 2027.",
             fontproperties=k.INTER, fontsize=12, color=k.HGREY)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 30
    ty = ch_top + int(ch_h * 0.12)
    d.text((tx, ty), "5.7", font=k.pil_font("en", True, 110), fill=k.RED, anchor="ra")
    k.block(d, tx, ty + 140, "نقطة بين سعر الإيداع والتضخم", k.pil_font("ar", True, 32), 310, "ar",
            k.GREY, 46)
    k.block(d, tx, ty + 250, "20.0 ناقص 14.3", k.pil_font("ar", False, 28), 310, "ar", k.GREY, 40)
    k.footer(img, d, "ar", "يعني إيه لصاحب الشركة؟",
             "كل يوم تأخير في التحصيل بيتمول بفلوس غالية. احسب تكلفة يوم المبيعات قبل ما توافق على أجل أطول.",
             "Source: Central Bank of Egypt, MPC Press Release, 17 December 2026")
    p = HERE / "2026-12-21-ar-chart.png"
    img.save(p)
    return p


def sat_chart():
    # Saudi Vision 2030 Annual Report 2025: SMEs 429 thousand (2016) -> 1.7 million (2025).
    # Side figure (text only): Monsha'at via SPA 16 Dec 2026: >1.83m SMEs end Q3 2026, +10.1% y/y.
    vals = [0.429, 1.7]
    img, d, y = k.frame("ar", "فريق مالي عن بُعد",
                        "عدد المنشآت صار 4 أضعاف ما كان في 2016، فهل كبرت إدارتها المالية معها؟",
                        "عدد المنشآت الصغيرة والمتوسطة في المملكة")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.06, 0.16, 0.52, 0.76])
    ax.bar(range(2), vals, color=[k.HMID, k.HNAVY], width=0.55)
    for i, s in enumerate(["429k", "1.7m"]):
        ax.text(i, vals[i] + 0.05, s, ha="center", fontproperties=k.INTER, fontsize=26, color=k.HGREY,
                fontweight="bold")
    ax.set_xticks(range(2))
    ax.set_xticklabels(["2016", "2025"], fontproperties=k.INTER, fontsize=18, color=k.HGREY)
    ax.set_ylim(0, 2.0)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 30
    ty = ch_top + int(ch_h * 0.12)
    d.text((tx, ty), "+10.1%", font=k.pil_font("en", True, 96), fill=k.RED, anchor="ra")
    k.block(d, tx, ty + 130, "نمو سنوي، لتتجاوز 1.83 مليون منشأة بنهاية الربع الثالث 2026",
            k.pil_font("ar", True, 30), 360, "ar", k.GREY, 44)
    k.block(d, tx, ty + 285, "حسب منشآت", k.pil_font("ar", False, 28), 360, "ar", k.GREY, 40)
    k.footer(img, d, "ar", "ماذا يعني ذلك للمالك؟",
             "النمو في العدد سهل. التوسع دون إعادة بناء الإدارة المالية هو ما يميّز المنشأة التي تكبر.",
             "Source: Saudi Vision 2030 Annual Report 2025; Monsha'at via SPA, 16 Dec 2026 (Q3 2026)")
    p = HERE / "2026-12-26-ar-chart.png"
    img.save(p)
    return p


if __name__ == "__main__":
    print(mon_chart())
    print(sat_chart())
