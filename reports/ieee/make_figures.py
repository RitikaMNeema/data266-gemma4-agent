"""Build the figures for the IEEE report (reports/ieee/figures/*.pdf).

Run from the repo root:  python3 reports/ieee/make_figures.py

Inputs (all in the repo):
  reports/ieee/data/task_stats.json   per-task stats computed from the competition tasks.jsonl
  LB scores below                      copied from reports/report.md section 3.2 (verified Kaggle refs)
  error taxonomy / reruns below        from logs/experiments/error_analysis.md and merge_decision.md
"""
import json
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.dates as mdates  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(exist_ok=True)

# Validated palette (light mode): series blue, highlight orange (always direct-labelled), gray reference.
BLUE = "#257de0"
ORANGE = "#f47230"
GRAY = "#8c8c8c"
TEXT = "#191919"
TEXT2 = "#666666"
GRID = "#e6e6e6"

COL_W = 3.45  # IEEE column width in inches

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 8,
    "axes.titlesize": 8,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 7,
    "axes.edgecolor": GRAY,
    "axes.labelcolor": TEXT,
    "xtick.color": TEXT2,
    "ytick.color": TEXT2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": GRID,
    "grid.linewidth": 0.6,
    "axes.axisbelow": True,
    "pdf.fonttype": 42,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf")
    plt.close(fig)


# ---------------------------------------------------------------- Fig. 1: dataset exploration
stats = json.loads((HERE / "data" / "task_stats.json").read_text())
fig, (a, b) = plt.subplots(1, 2, figsize=(COL_W, 1.55), gridspec_kw={"width_ratios": [1, 1.1]})
repos = sorted(stats["by_repo"].items(), key=lambda kv: kv[1])
NAMES = {"fastapi": "FastAPI", "rich": "Rich", "requests": "Requests", "httpx": "HTTPX"}
a.barh([NAMES[r] for r, _ in repos], [n for _, n in repos],
       color=BLUE, height=0.6)
for i, (_, n) in enumerate(repos):
    a.text(n + 1.5, i, str(n), va="center", color=TEXT, fontsize=7)
a.set_xlabel("Tasks")
a.set_title("(a) Tasks per repository", loc="left")
a.grid(axis="y", visible=False)
a.set_xlim(0, 80)

hist = stats["nfiles_hist"]
xs = ["1", "2", "3", "4", "5+"]
ys = [hist.get(k, 0) for k in ["1", "2", "3", "4", "5"]]
b.bar(xs, ys, color=BLUE, width=0.62)
for x, y in zip(xs, ys):
    b.text(x, y + 2, str(y), ha="center", color=TEXT, fontsize=7)
b.set_xlabel("Files in reference fix")
b.set_ylabel("Tasks")
b.set_title("(b) Fix size (files)", loc="left")
b.grid(axis="x", visible=False)
b.set_ylim(0, 105)
fig.tight_layout(w_pad=1.2)
save(fig, "fig_data")

# ---------------------------------------------------------------- Fig. 3: LB over time
# (date, label, score) — every scored Group 4 submission, report.md section 3.2
LB = [
    ("2026-10-27", "Baseline", 0.12), ("2026-10-28", "Structured CoT", 0.06),
    ("2026-10-30", "Fast v1", 0.12), ("2026-10-30", "Fast v2", 0.08),
    ("2026-10-31", "Fast v3", 0.13), ("2026-11-02", "Fast v4", 0.13),
    ("2026-11-04", "Names-first", 0.12), ("2026-11-06", "Graph retrieval", 0.12),
    ("2026-11-06", "Multi-agent", 0.08), ("2026-11-09", "LoRA v1", 0.10),
    ("2026-11-10", "Seq. pipeline", 0.13), ("2026-11-11", "Par. ensemble", 0.10),
    ("2026-11-12", "Pipeline 4.5 min", 0.13), ("2026-11-13", "Pipeline v2", 0.01),
    ("2026-11-13", "Tejas verify loop", 0.10), ("2026-11-14", "Budget-Fit v1", 0.13),
    ("2026-11-15", "Budget-Fit v2", 0.12), ("2026-11-16", "Budget-Fit v9", 0.17),
    ("2026-11-17", "Budget-Fit v10", 0.17), ("2026-11-18", "Budget-Fit v11", 0.15),
    ("2026-11-18", "Ameya BF v1", 0.17), ("2026-11-19", "Ameya BF v2", 0.15),
    ("2026-11-19", "v10 rerun", 0.13), ("2026-11-20", "Budget-Fit v12", 0.15),
    ("2026-11-20", "Prathmesh verify loop", 0.13), ("2026-11-23", "Ameya BF v3 (= v10)", 0.18),
    ("2026-11-23", "v9 rerun", 0.15), ("2026-11-24", "Rajesh verify loop", 0.15),
    ("2026-11-26", "Static gate", 0.15), ("2026-11-26", "Self-Check", 0.13),
    ("2026-11-28", "Revert-and-Retry v2", 0.13), ("2026-11-29", "Lean schema", 0.17),
]
d = [date.fromisoformat(x) for x, _, _ in LB]
s = [v for _, _, v in LB]
best, run = [], 0
for v in s:
    run = max(run, v)
    best.append(run)
fig, ax = plt.subplots(figsize=(COL_W, 1.9))
ax.axhline(0.12, color=GRAY, lw=1, ls=(0, (4, 3)))
ax.text(date(2026, 11, 30), 0.116, "baseline 0.12", color=TEXT2, fontsize=6.5, va="top", ha="right")
ax.step(d, best, where="post", color=ORANGE, lw=2, label="Team best so far")
ax.scatter(d, s, s=16, color=BLUE, edgecolor="white", linewidth=0.6, zorder=3, label="Submission")
ax.annotate("0.18 best", (date(2026, 11, 23), 0.18), xytext=(-40, 4), textcoords="offset points",
            color=TEXT, fontsize=6.5)
ax.annotate("Budget-Fit v9 0.17", (date(2026, 11, 16), 0.17), xytext=(-62, 4), textcoords="offset points",
            color=TEXT, fontsize=6.5)
ax.annotate("shared /tmp file 0.01", (date(2026, 11, 13), 0.01), xytext=(-5, -1), textcoords="offset points",
            color=TEXT, fontsize=6.5, ha="right", va="center")
ax.set_ylabel("Public LB (fraction resolved)")
ax.set_ylim(-0.005, 0.205)
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
ax.grid(axis="x", visible=False)
ax.legend(loc="lower right", frameon=False, ncol=1, borderaxespad=0.2, handletextpad=0.3, columnspacing=0.8)
save(fig, "fig_lb_timeline")

# ---------------------------------------------------------------- Fig. 4: best LB per strategy family
FAM = [
    ("Structured CoT (ReAct-style)", 0.06), ("Multi-agent analyzer+coder", 0.08),
    ("LoRA v1 adapter", 0.10), ("Parallel locator ensemble", 0.10),
    ("Graph retrieval + cookbooks", 0.12), ("Names-first localization", 0.12),
    ("Fast loop (6 min)", 0.13), ("Sequential pipeline", 0.13),
    ("Self-Check / Revert-Retry", 0.13), ("Static-analysis gate", 0.15),
    ("Patch verification loop", 0.15), ("Lean-schema Budget-Fit", 0.17),
    ("Budget-Fit (8 min, think 4096)", 0.18),
]
fig, ax = plt.subplots(figsize=(COL_W, 2.55))
names = [n for n, _ in FAM]
vals = [v for _, v in FAM]
colors = [ORANGE if v == max(vals) else BLUE for v in vals]
ax.barh(names, vals, color=colors, height=0.62)
ax.axvline(0.12, color=GRAY, lw=1, ls=(0, (4, 3)))
ax.text(0.1235, 0, "baseline", color=TEXT2, fontsize=6.5, va="center")
for i, v in enumerate(vals):
    ax.text(v + 0.003, i, f"{v:.2f}", va="center", color=TEXT, fontsize=6.8,
            fontweight="bold" if v == max(vals) else "normal")
ax.set_xlabel("Best public LB score in family")
ax.set_xlim(0, 0.215)
ax.grid(axis="y", visible=False)
save(fig, "fig_strategy")

# ---------------------------------------------------------------- Fig. 5: error taxonomy + noise
fig, (a, b) = plt.subplots(1, 2, figsize=(COL_W, 1.6), gridspec_kw={"width_ratios": [1.35, 1]})
TAX = [("Empty patch", 1), ("Wrong file", 3), ("Right file,\nwrong fix", 6), ("Missed files", 6), ("Passed", 16)]
a.barh([t for t, _ in TAX], [n for _, n in TAX], color=[BLUE] * 4 + [GRAY], height=0.6)
for i, (_, n) in enumerate(TAX):
    a.text(n + 0.3, i, str(n), va="center", color=TEXT, fontsize=7)
a.set_xlabel("val32 tasks (v10)")
a.set_title("(a) Outcome per task", loc="left")
a.set_xlim(0, 19)
a.grid(axis="y", visible=False)

RERUN = {"v9 files": [0.17, 0.15], "v10 files": [0.17, 0.13, 0.18]}
for i, (k, vs) in enumerate(RERUN.items()):
    b.plot([i, i], [min(vs), max(vs)], color=GRAY, lw=1.2, zorder=1)
    b.scatter([i] * len(vs), vs, s=22, color=BLUE, edgecolor="white", linewidth=0.6, zorder=2)
    for v in vs:
        b.text(i + 0.12, v, f"{v:.2f}", va="center", color=TEXT, fontsize=6.5)
b.set_xticks([0, 1], list(RERUN))
b.set_xlim(-0.5, 1.7)
b.set_ylim(0.11, 0.19)
b.set_ylabel("Public LB")
b.set_title("(b) Identical reruns", loc="left")
b.grid(axis="x", visible=False)
fig.tight_layout(w_pad=1.0)
save(fig, "fig_errors_noise")

print("wrote", sorted(p.name for p in OUT.glob("*.pdf")))
