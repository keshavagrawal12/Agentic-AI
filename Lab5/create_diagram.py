"""Draws the multi-agent architecture diagram (architecture_diagram.png)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(14, 8.5))
ax.set_xlim(0, 14); ax.set_ylim(0, 8.5); ax.axis("off")


def box(x, y, w, h, text, color, size=10.5, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.15",
                                fc=color, ec="#333333", lw=1.5))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            fontweight="bold" if bold else "normal", linespacing=1.4)


def arrow(a, b, curve=0.0, dashed=False):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=18, lw=1.8, color="#222222",
                                 connectionstyle=f"arc3,rad={curve}", linestyle="--" if dashed else "-"))


ax.text(7, 8.0, "Race Strategy Team: Multi-Agent Architecture (AutoGen)", ha="center", fontsize=17, fontweight="bold")

# Inputs
box(0.3, 5.5, 2.8, 1.2, "User request\n(checked by validate_request)", "#FFF2CC", 10)
box(0.3, 3.7, 2.8, 1.3, "Season data\ndata/race_results.csv\n(Pandas text summary)", "#FFF2CC", 10)

# Group chat container
ax.add_patch(FancyBboxPatch((3.7, 2.3), 7.2, 4.9, boxstyle="round,pad=0.05,rounding_size=0.2",
                            fc="#F3F3F3", ec="#555555", lw=2, linestyle="--"))
ax.text(7.3, 6.8, "RoundRobinGroupChat (group chat)", ha="center", fontsize=12.5, fontweight="bold")

box(4.0, 4.9, 2.1, 1.4, "1. DataAnalyst\nReports key facts\nfrom the data", "#DDEBF7", 9.5, True)
box(6.25, 4.9, 2.1, 1.4, "2. RaceStrategist\nGives 3 practical\nrecommendations", "#E2EFDA", 9.5, True)
box(8.5, 4.9, 2.1, 1.4, "3. ChiefReviewer\nChecks the work,\nrevises or approves", "#FCE4D6", 9.5, True)
arrow((6.1, 5.6), (6.25, 5.6)); arrow((8.35, 5.6), (8.5, 5.6))

# Feedback loop under the agents
arrow((9.55, 4.9), (5.05, 4.9), curve=-0.16)
ax.text(7.3, 3.75, "If the reviewer writes REVISE, the chat goes back to the DataAnalyst (feedback loop)",
        ha="center", fontsize=9, style="italic")

# Termination
box(4.0, 2.55, 6.6, 0.8, "Stops when ChiefReviewer writes APPROVED\nor when the maximum message limit is reached", "#F8CBAD", 9.5)

# Language model
box(4.2, 0.35, 6.2, 1.0, "Language model: Groq free tier (llama-3.3-70b-versatile)\nor local Ollama, through OpenAIChatCompletionClient", "#E4DFEC", 10)
for x in (5.05, 7.3, 9.55):
    arrow((x, 1.35), (x, 2.3), dashed=True)
ax.text(10.7, 1.8, "every agent sends its\nmessages to the model", fontsize=9, style="italic")

# Outputs
box(11.4, 4.9, 2.3, 1.4, "Final report\n(approved message of\nChiefReviewer)", "#C6E0B4", 9.5, True)
box(11.4, 2.9, 2.3, 1.3, "Saved records\nlogs/*.txt\noutputs/test_results.csv", "#C6E0B4", 9.5)
arrow((10.6, 5.6), (11.4, 5.6))
arrow((12.55, 4.9), (12.55, 4.2))
arrow((3.1, 6.1), (4.0, 5.9))
arrow((3.1, 4.35), (4.0, 5.1))
plt.savefig("architecture_diagram.png", dpi=170, bbox_inches="tight", facecolor="white")
