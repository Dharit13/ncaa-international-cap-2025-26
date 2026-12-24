"""Draw chart.png from tables/by_sport.csv: groups with at least 100 teams and at least 10% over on the hometown count."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
INK, MUTED, GRID, LINE, LOW, HIGH = "#191919", "#666666", "#e4e4e4", "#c9c9c9", "#8a8a8a", "#257de0"
NAMES = {"track_indoor": "indoor track", "track_outdoor": "outdoor track", "swimming": "swimming and diving"}

every = d = pd.read_csv(HERE / "tables/by_sport.csv")
d = d[(d.teams >= 100) & (d.teams_over / d.teams >= .10)].copy()
d["low"], d["high"] = 100 * d.over_matched_to_ncaa / d.teams, 100 * d.teams_over / d.teams
d = d.sort_values("high").reset_index(drop=True)
label = [f"{g}'s {NAMES.get(s, s.replace('_', ' '))}" for s, g in zip(d.sport, d.gender)]

plt.rcParams.update({"font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 9, "ytick.labelsize": 8, "text.color": INK})
fig, ax = plt.subplots(figsize=(6.5, 2.9), dpi=300)
ax.hlines(d.index, d.low, d.high, color=LINE, lw=2, zorder=2)
ax.scatter(d.low, d.index, s=44, marker="D", color=LOW, edgecolor="white", linewidth=1.5, zorder=3, label="Matched count")
ax.scatter(d.high, d.index, s=52, color=HIGH, edgecolor="white", linewidth=1.5, zorder=3, label="Hometown count")
ax.set_yticks(d.index, label)
ax.set_ylim(-.7, len(d) + .6)
ax.set_xlim(0, 80)
ax.set_xticks(range(0, 81, 20), [f"{x}%" for x in range(0, 81, 20)])
ax.xaxis.grid(True, color=GRID, lw=.8)
ax.set_axisbelow(True)
ax.tick_params(length=0, colors=MUTED)
for t in ax.get_yticklabels():
    t.set_color(INK)
for s in ax.spines.values():
    s.set_visible(False)
ax.text(1.02, len(d) - .1, "Teams over,\nhometown count", transform=ax.get_yaxis_transform(), color=MUTED, ha="left", linespacing=1.1)
for y, (o, n) in enumerate(zip(d.teams_over, d.teams)):
    ax.text(1.02, y, f"{o:,} of {n:,}", transform=ax.get_yaxis_transform(), va="center", color=INK, fontsize=8)
ax.set_xlabel("Share of teams over (hometown is not citizenship; the cap is not in force)", color=MUTED, labelpad=2)
ax.set_title("Share of teams that would have been over a 20% cap on\ninternational athletes, 2025-26 rosters", loc="left", x=-.02, pad=22, fontsize=10.5, fontweight="bold", color=INK)
ax.text(0, -.165, f"The {len(d)} groups, of {len(every)} in all, with at least 100 teams and at least 10% over on the hometown count.\nSource: hometowns on school rosters, counted by Dharit Shah; matched count with NCAA shares for 2025-26.", transform=ax.transAxes, color=MUTED, fontsize=8, va="top")
ax.legend(loc="lower left", bbox_to_anchor=(-.02, 1.0), ncol=2, frameon=False, handletextpad=.4, columnspacing=1.6, borderpad=0)
fig.savefig(HERE / "chart.png", bbox_inches="tight", facecolor="white", metadata={"Software": None})
print(len(d), "groups drawn:", ", ".join(label[::-1]))
