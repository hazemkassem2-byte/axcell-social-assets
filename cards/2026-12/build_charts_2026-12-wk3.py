"""Charts for the week 13-19 Dec 2026 (1080x1350, Axcell brand).

- 2026-12-14-ar-chart.png: Central Bank of Egypt, CPI Press Release November 2026 (10 Dec 2026).
- 2026-12-16-en-chart.png: Wamda with Digital Digest, MENA startup funding, November 2026 (7 Dec 2026).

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
    # CBE CPI Press Release Nov 2026: urban headline m/m 0.3% (Nov 2025), 0.7% (Oct 2026), 1.7% (Nov 2026);
    # urban headline y/y 14.3% (Nov 2026) vs 12.7% (Oct 2026).
    vals = [0.3, 0.7, 1.7]
    img, d, y = k.frame("ar", "لوحة صاحب القرار",
                        "الأسعار زادت 1.7% في نوفمبر لوحده… أكتر من 5 أضعاف نوفمبر اللي فات",
                        "التضخم الشهري في الحضر (التغير في الأسعار خلال الشهر)")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.05, 0.14, 0.56, 0.78])
    ax.bar(range(3), vals, color=[k.HMID, k.HMID, k.HRED], width=0.6)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.06, f"{v:.1f}%", ha="center", fontproperties=k.INTER, fontsize=24, color=k.HGREY,
                fontweight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["Nov 2025", "Oct 2026", "Nov 2026"], fontproperties=k.INTER, fontsize=16, color=k.HGREY)
    ax.set_ylim(0, 2.0)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 30
    ty = ch_top + int(ch_h * 0.14)
    d.text((tx, ty), "14.3%", font=k.pil_font("en", True, 104), fill=k.RED, anchor="ra")
    k.block(d, tx, ty + 135, "التضخم السنوي في الحضر في نوفمبر 2026", k.pil_font("ar", True, 32), 340, "ar",
            k.GREY, 46)
    k.block(d, tx, ty + 245, "بعد 12.7% في أكتوبر", k.pil_font("ar", False, 28), 340, "ar", k.GREY, 40)
    k.footer(img, d, "ar", "يعني إيه لصاحب الشركة؟",
             "عرض سعر صالح 3 شهور ممكن يخسر حوالي 5% من التكلفة. قصّر الصلاحية أو حط بند تعديل سعر.",
             "Source: Central Bank of Egypt, CPI Press Release November 2026 (10 Dec 2026); "
             "urban headline CPI from CAPMAS data")
    p = HERE / "2026-12-14-ar-chart.png"
    img.save(p)
    return p


def en_chart():
    # Wamda (with Digital Digest), Nov 2026: $681.1m across 55 deals; debt $454.6m (3 transactions, 67%);
    # later-stage 4 deals $153m; early-stage 40 startups $70.8m (just over 10%).
    vals = [454.6, 153.0, 70.8]
    img, d, y = k.frame("en", "INVESTOR LENS",
                        "Two-thirds of November's MENA startup funding was debt. Lenders read receivables.",
                        "MENA startup funding, November 2026, US$ millions (total $681.1m, 55 deals)")
    ch_top, ch_h = y + 30, H - 330 - (y + 30) - 30
    cw = W - 2 * M
    fig = plt.figure(figsize=(cw / 100, ch_h / 100))
    fig.patch.set_facecolor("white")
    ax = bars_axes(fig, [0.05, 0.22, 0.60, 0.70])
    ax.bar(range(3), vals, color=[k.HRED, k.HNAVY, k.HMID], width=0.6)
    for i, s in enumerate(["$454.6m", "$153.0m", "$70.8m"]):
        ax.text(i, vals[i] + 12, s, ha="center", fontproperties=k.INTER, fontsize=21, color=k.HGREY,
                fontweight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(["Debt\n(3 deals)", "Later stage\n(4 deals)", "Early stage\n(40 startups)"],
                       fontproperties=k.INTER, fontsize=15, color=k.HGREY)
    ax.set_ylim(0, 520)
    fig.text(0.05, 0.04, "Categories as reported by Wamda; other deals not shown.",
             fontproperties=k.INTER, fontsize=12.5, color=k.HGREY)
    img.paste(k.fig_to_img(fig, cw, ch_h), (M, ch_top))
    tx = M + cw - 300
    ty = ch_top + int(ch_h * 0.12)
    d.text((tx, ty), "67%", font=k.pil_font("en", True, 104), fill=k.RED, anchor="la")
    k.block(d, tx, ty + 130, "of the month's total was debt financing", k.pil_font("en", True, 28), 270, "en",
            k.GREY, 36)
    k.block(d, tx, ty + 255, "Egypt: 4 startups raised $25.7m (October: $1.7m)", k.pil_font("en", False, 24),
            270, "en", k.GREY, 32)
    k.footer(img, d, "en", "So what for owners",
             "Big cheques follow clean receivables and audited history. Build that ledger before you raise.",
             "Source: Wamda with Digital Digest, MENA startup funding report, November 2026 (published 7 Dec 2026)")
    p = HERE / "2026-12-16-en-chart.png"
    img.save(p)
    return p


if __name__ == "__main__":
    print(ar_chart())
    print(en_chart())
