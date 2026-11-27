"""
matplotlib_charts.py
--------------------
Bar chart, line graph and pie chart using Matplotlib.
Every chart has a title, axis labels and a legend.
"""

import matplotlib.pyplot as plt


def plot_bar_chart(activity_time):
    """Bar chart: time spent on each activity type.

    activity_time: Series (index = activity type, values = total minutes)
    """
    fig, ax = plt.subplots(figsize=(9, 5))

    bars = ax.bar(
        activity_time.index,
        activity_time.values,
        color="#4C72B0",
        label="Total Time (Minutes)",
    )
    ax.bar_label(bars, fmt="%.0f", padding=2)
    ax.margins(y=0.1)  # a little headroom for the value labels

    ax.set_title("Time Spent on Each Activity Type")
    ax.set_xlabel("Activity Type")
    ax.set_ylabel("Duration (Minutes)")
    ax.legend()
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")

    fig.tight_layout()
    plt.show()


def plot_line_graph(daily_calories):
    """Line graph: calories burned over time.

    daily_calories: Series (index = date, values = calories that day)
    """
    fig, ax = plt.subplots(figsize=(10, 5))

    ax.plot(
        daily_calories.index,
        daily_calories.values,
        marker="o",
        color="#DD8452",
        label="Calories Burned",
    )

    ax.set_title("Calories Burned Over Time")
    ax.set_xlabel("Date")
    ax.set_ylabel("Calories Burned")
    ax.legend()
    ax.grid(True, alpha=0.3)

    fig.autofmt_xdate()
    fig.tight_layout()
    plt.show()


def plot_pie_chart(activity_counts):
    """Pie chart: percentage distribution of activities.

    activity_counts: Series (index = activity type, values = sessions)
    """
    fig, ax = plt.subplots(figsize=(8, 6))

    wedges, _texts, _autotexts = ax.pie(
        activity_counts.values,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.8,
    )

    ax.set_title("Percentage Distribution of Activities")
    ax.legend(
        wedges,
        activity_counts.index,
        title="Activity Type",
        loc="center left",
        bbox_to_anchor=(1.0, 0.5),
    )
    ax.axis("equal")

    fig.subplots_adjust(right=0.75)
    plt.show()
