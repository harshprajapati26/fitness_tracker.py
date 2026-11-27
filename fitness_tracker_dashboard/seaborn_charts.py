"""
seaborn_charts.py
-----------------
Heatmap and chart styling using Seaborn.
(Matplotlib is only imported here to create the figure and show it.)
"""

import seaborn as sns
import matplotlib.pyplot as plt

DURATION_COLUMN = "Duration (Minutes)"
CALORIES_COLUMN = "Calories Burned"


def apply_theme():
    """Give every chart a clean Seaborn look."""
    sns.set_theme(style="whitegrid")


def plot_heatmap(data):
    """Heatmap: correlation between exercise duration and calories burned."""
    correlation = data[[DURATION_COLUMN, CALORIES_COLUMN]].corr()

    fig, ax = plt.subplots(figsize=(7, 5))

    sns.heatmap(
        correlation,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        linewidths=0.5,
        cbar_kws={"label": "Correlation coefficient"},
        ax=ax,
    )

    ax.set_title("Correlation: Exercise Duration vs Calories Burned")

    fig.tight_layout()
    plt.show()
