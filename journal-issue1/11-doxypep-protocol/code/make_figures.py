"""Figures for the protocol article. Counts and times are those verified on 8 December 2026
(see ../CHECKS.md). matplotlib; no random numbers."""
from datetime import datetime
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "figures"
DONE, TODO, EDGE = "#cfe3f5", "#ffffff", "#27394f"

def box(ax, x, y, w, h, text, done):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                 fc=DONE if done else TODO, ec=EDGE, lw=1.2, ls="-" if done else "--"))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.4)

def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="->", color=EDGE, lw=1.1))

fig, ax = plt.subplots(figsize=(7.2, 8.0))
ax.set_xlim(0, 10); ax.set_ylim(0, 11.4); ax.axis("off")
box(ax, 0.3, 10.1, 4.4, 1.0, "PubMed\n2,407 records\n(main query 2,393)", True)
box(ax, 5.3, 10.1, 4.4, 1.0, "ClinicalTrials.gov\n497 records\n(intervention query 489)", True)
box(ax, 1.5, 8.55, 7.0, 0.95, "2,904 records scored twice by an AI model (prompts A and B)\n2,888 and 2,889 valid scores", True)
box(ax, 1.5, 6.95, 7.0, 1.05, "261 retained (either score 25 or more, or score missing)\n+ 4 retained through registry-publication links (amendment 2.3)\n= 265 retained; 2,639 excluded by AI alone", True)
box(ax, 1.5, 5.55, 7.0, 0.85, "Human queue frozen: 315 records\n(265 retained + 50 randomly sampled AI exclusions)", True)
box(ax, 1.5, 4.1, 7.0, 0.85, "Two independent human screeners, adjudication,\nfull-text eligibility (0 responses recorded)", False)
box(ax, 1.5, 2.65, 7.0, 0.85, "Duplicate human extraction and RoB 2\n(0 responses recorded)", False)
box(ax, 0.3, 0.55, 4.4, 1.4, "Clinical question:\nplanned bounds for resistant burden\nnot calculated (one conditional,\nunverified episode illustration run)", False)
box(ax, 5.3, 0.55, 4.4, 1.4, "Molecular question:\nplanned analysis not completed\n(exploratory models already fitted,\nunverified)", False)
arrow(ax, 2.5, 10.05, 4.0, 9.55); arrow(ax, 7.5, 10.05, 6.0, 9.55)
for a, b in [(8.5, 8.05), (6.9, 6.45), (5.5, 5.0), (4.05, 3.55)]:
    arrow(ax, 5, a, 5, b)
arrow(ax, 3.5, 2.6, 2.5, 2.0); arrow(ax, 6.5, 2.6, 7.5, 2.0)
ax.add_patch(FancyBboxPatch((0.3, 0.0), 0.35, 0.22, boxstyle="square,pad=0", fc=DONE, ec=EDGE))
ax.text(0.75, 0.11, "done before this article", va="center", fontsize=8)
ax.add_patch(FancyBboxPatch((4.2, 0.0), 0.35, 0.22, boxstyle="square,pad=0", fc=TODO, ec=EDGE, ls="--"))
ax.text(4.65, 0.11, "planned analysis not completed", va="center", fontsize=8)
fig.savefig(OUT / "figure1_workflow_status.png", dpi=400, bbox_inches="tight"); plt.close(fig)

t = lambda s: datetime.strptime("2026-12-08 " + s, "%Y-%m-%d %H:%M:%S")
events = [
    ("14:00:00", "Molecular repository downloaded; later inspected", False),
    ("14:14:30", "PubMed search run", False),
    ("14:18:33", "ClinicalTrials.gov search run", False),
    ("14:19:46", "Protocol 2.1 first made public (GitHub commit aa16a86)", True),
    ("16:50:42", "Protocol 2.2 public: fast-screening rules and prompts (1b81090)", True),
    ("16:52:08", "AI screening starts", False),
    ("17:15:37", "Amendment 2.3 public, during AI screening (bbd5035)", True),
    ("17:20:34", "AI screening ends", False),
    ("17:21:54", "Human queue of 315 records frozen (local commit)", False),
    ("23:19:07", "Exploratory analysis specification fixed (local commit, not public)", False),
    ("23:25:57", "Exploratory molecular models and conditional episode bounds run", False),
    ("D+1 15:27", "Threshold paper full text and supplements imported (local commit ca2ecf1)", False),
]
fig, ax = plt.subplots(figsize=(7.2, 4.8))
for i, (clock, label, public) in enumerate(events):
    y = len(events) - i
    ax.plot([0.9], [y], marker="s" if public else "o", ms=8, color="#1f5f99" if public else "#555555")
    ax.text(0.1, y, clock[:5] if not clock.startswith("D+1") else "9 Dec", va="center", fontsize=9, family="DejaVu Sans Mono")
    ax.text(1.2, y, label, va="center", fontsize=9)
ax.plot([0.9, 0.9], [1, len(events)], color="#999999", lw=1, zorder=0)
ax.set_xlim(0, 10); ax.set_ylim(0.3, len(events) + 0.7); ax.axis("off")
ax.set_title("8 December 2026 (UTC), plus one event on 9 December. Square = public protocol version; circle = research activity", fontsize=9)
fig.savefig(OUT / "figure2_timeline.png", dpi=400, bbox_inches="tight"); plt.close(fig)
print("figures written")
