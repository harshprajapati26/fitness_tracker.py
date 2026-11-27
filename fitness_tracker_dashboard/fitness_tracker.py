"""
Personal Fitness Tracker Dashboard
==================================
Main program. It logs, analyzes, filters and visualizes fitness activities.

The work is split into one module per library so every file stays small:

    file_handler.py      -> os          (file paths and file checks)
    numpy_analysis.py    -> NumPy       (averages, percentages, growth rates)
    pandas_handler.py    -> Pandas      (load, clean, group, filter data)
    matplotlib_charts.py -> Matplotlib  (bar chart, line graph, pie chart)
    seaborn_charts.py    -> Seaborn     (heatmap and chart theme)

Run with:  python fitness_tracker.py
"""

import math
from datetime import datetime

import file_handler as fh
import pandas_handler as ph
import numpy_analysis as na
import matplotlib_charts as mc
import seaborn_charts as sc


# =====================================================================
# FitnessTracker class (OOP)
# =====================================================================
class FitnessTracker:
    """Logs, analyzes, filters and visualizes personal fitness activities."""

    def __init__(self, filename=fh.DEFAULT_CSV_NAME):
        self.filename = fh.get_csv_path(filename)
        self.activities = []  # activities logged during this session (list)

        # Load and clean the dataset (empty DataFrame if no file yet)
        self.df = ph.load_data(self.filename)

        # Create the CSV file with headers if it does not exist yet
        if not fh.file_exists(self.filename) or fh.is_file_empty(self.filename):
            ph.save_data(self.df, self.filename)

    # -----------------------------------------------------------------
    # 1. Log a new activity
    # -----------------------------------------------------------------
    def log_activity(self, activity_type, duration, calories):
        """Validate and log a new activity, then save it to the CSV file."""
        activity_type = str(activity_type).strip()

        try:
            duration = float(duration)
            calories = float(calories)
        except (TypeError, ValueError):
            print("\nDuration and calories must be numbers.")
            return False

        # Validation with control structures
        if not activity_type:
            print("\nActivity type cannot be empty.")
            return False

        if not (math.isfinite(duration) and duration > 0):
            print("\nDuration must be a positive number.")
            return False

        if not (math.isfinite(calories) and calories > 0):
            print("\nCalories burned must be a positive number.")
            return False

        # Keep a record in the list (array) of this session's activities
        self.activities.append({
            "Date": ph.today_string(),
            "Activity Type": activity_type,
            "Duration (Minutes)": duration,
            "Calories Burned": calories,
        })

        self.df = ph.add_record(self.df, activity_type, duration, calories)
        ph.save_data(self.df, self.filename)

        print("\nActivity logged successfully!")
        return True

    # -----------------------------------------------------------------
    # 2. Calculate health metrics
    # -----------------------------------------------------------------
    def calculate_metrics(self):
        """Print total calories, average duration and activity frequency."""
        if self.df.empty:
            print("\nNo data available. Log some activities first!")
            return None

        durations = self.df["Duration (Minutes)"].to_numpy()
        calories = self.df["Calories Burned"].to_numpy()
        metrics = na.calculate_basic_metrics(durations, calories)

        daily = ph.daily_totals(self.df).to_numpy()
        metrics["average_daily_calories"] = na.daily_average(daily)
        metrics["improvement"] = (
            na.percentage_improvement(daily[0], daily[-1])
            if daily.size >= 2 else None
        )
        metrics["average_growth"] = na.average_growth_rate(daily)

        frequency = ph.activity_counts(self.df)
        percentages = na.percentage_distribution(frequency.to_numpy())

        print("\n============== FITNESS METRICS ==============")
        print(f"Total activities            : {metrics['total_activities']}")
        print(f"Total calories burned       : {metrics['total_calories']:.0f}")
        print(f"Average calories / activity : {metrics['average_calories']:.2f}")
        print(f"Highest / lowest calories   : {metrics['max_calories']:.0f} / {metrics['min_calories']:.0f}")
        print(f"Total time spent (minutes)  : {metrics['total_duration']:.0f}")
        print(f"Average duration (minutes)  : {metrics['average_duration']:.2f}")
        print(f"Average calories / minute   : {metrics['average_calories_per_minute']:.2f}")
        print(f"Average daily calories      : {metrics['average_daily_calories']:.2f}")

        if metrics["improvement"] is not None:
            print(f"Change, first to last day   : {metrics['improvement']}%")
        if metrics["average_growth"] is not None:
            print(f"Average day-to-day change   : {metrics['average_growth']}%")

        print("\nActivity frequency:")
        for (name, count), percent in zip(frequency.items(), percentages):
            print(f"  {name:<18} {count:>3} sessions ({percent}%)")

        print("=============================================")
        return metrics

    # -----------------------------------------------------------------
    # 3. Filter activities
    # -----------------------------------------------------------------
    def filter_activities(self, condition):
        """Filter by activity type and/or date range.

        condition is a dictionary, for example:
            {"type": "Running", "start_date": datetime(...), "end_date": datetime(...)}
        """
        if self.df.empty:
            print("\nNo data available. Log some activities first!")
            return self.df

        result = ph.filter_data(
            self.df,
            activity_type=condition.get("type"),
            start_date=condition.get("start_date"),
            end_date=condition.get("end_date"),
        )

        if result.empty:
            print("\nNo matching activities found.")
        else:
            print("\n============ FILTERED ACTIVITIES ============")
            print(ph.format_for_display(result).to_string(index=False))
            print(
                f"\nMatches: {len(result)} | "
                f"Total calories: {result['Calories Burned'].sum():.0f} | "
                f"Total minutes: {result['Duration (Minutes)'].sum():.0f}"
            )

        return result

    # -----------------------------------------------------------------
    # 4. Generate report
    # -----------------------------------------------------------------
    def generate_report(self):
        """Print a summary of the fitness data."""
        if self.df.empty:
            print("\nNo data available. Log some activities first!")
            return

        first_day = self.df["Date"].min().strftime(ph.DATE_FORMAT)
        last_day = self.df["Date"].max().strftime(ph.DATE_FORMAT)

        summary = ph.group_by_activity(self.df)
        daily = ph.daily_totals(self.df)
        frequency = ph.activity_counts(self.df)

        print("\n================= FITNESS REPORT =================")
        print(f"Period covered      : {first_day} to {last_day}")
        print(f"Days with activity  : {len(daily)}")
        print(f"Total activities    : {len(self.df)}")
        print(f"Total calories      : {self.df['Calories Burned'].sum():.0f}")
        print(f"Total time (min)    : {self.df['Duration (Minutes)'].sum():.0f}")

        print("\n--- Activity-wise Summary ---")
        print(summary.to_string())

        print("\n--- Weekly Trends ---")
        weekly = ph.weekly_trends(self.df)
        rates = na.growth_rates(weekly["Total Calories"].to_numpy())
        weekly["Calories Change vs Prev Week (%)"] = [float("nan")] + list(rates)
        print(weekly.to_string(na_rep="-"))

        print("\n--- Highlights ---")
        print(f"Most frequent activity   : {frequency.index[0]} ({frequency.iloc[0]} sessions)")
        print(f"Most calories burned     : {summary['Total Calories'].idxmax()}")
        print(f"Most efficient activity  : {summary['Avg Calories/Min'].idxmax()} (highest calories per minute)")
        print(f"Best day                 : {daily.idxmax().strftime(ph.DATE_FORMAT)} ({daily.max():.0f} calories)")
        print("==================================================")

    # -----------------------------------------------------------------
    # 5. Visualizations
    # -----------------------------------------------------------------
    def show_charts(self, chart="all"):
        """Show one chart ('bar', 'line', 'pie', 'heatmap') or 'all' of them."""
        if self.df.empty:
            print("\nNo data available for charts. Log some activities first!")
            return

        sc.apply_theme()

        if chart in ("bar", "all"):
            mc.plot_bar_chart(ph.total_time_by_activity(self.df))

        if chart in ("line", "all"):
            mc.plot_line_graph(ph.daily_totals(self.df))

        if chart in ("pie", "all"):
            mc.plot_pie_chart(ph.activity_counts(self.df))

        if chart in ("heatmap", "all"):
            if len(self.df) < 2:
                print("\nThe heatmap needs at least 2 activities.")
            else:
                sc.plot_heatmap(self.df)

    # -----------------------------------------------------------------
    # 6. View all activities
    # -----------------------------------------------------------------
    def view_all(self):
        """Print the whole dataset."""
        if self.df.empty:
            print("\nNo activities available.")
            return

        print("\n================ ALL ACTIVITIES ================")
        print(ph.format_for_display(self.df).to_string(index=False))


# =====================================================================
# User input helpers (control structures)
# =====================================================================
def get_activity_name(prompt):
    """Keep asking until a valid activity name (letters only) is typed."""
    while True:
        name = input(prompt).strip()
        letters_only = name.replace(" ", "").replace("-", "")

        if name and letters_only.isalpha():
            return ph.format_activity_name(name)

        print("Activity type must contain letters only (e.g. Running, Weight Training).")


def get_positive_number(prompt):
    """Keep asking until a positive number is typed."""
    while True:
        text = input(prompt).strip()

        try:
            number = float(text)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if not math.isfinite(number) or number <= 0:
            print("The value must be a positive number.")
            continue

        return number


def get_optional_date(prompt):
    """Ask for a date (YYYY-MM-DD). Pressing Enter skips it and returns None."""
    while True:
        text = input(prompt).strip()

        if text == "":
            return None

        try:
            return datetime.strptime(text, "%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD (e.g. 2025-01-15) or press Enter to skip.")


# =====================================================================
# Menus
# =====================================================================
def log_activity_menu(tracker):
    print("\n============== LOG NEW ACTIVITY ==============")
    activity = get_activity_name("Activity type (e.g. Running, Yoga, Cycling): ")
    duration = get_positive_number("Duration (minutes): ")
    calories = get_positive_number("Calories burned: ")

    tracker.log_activity(activity, duration, calories)


def filter_menu(tracker):
    print("\n============== FILTER ACTIVITIES ==============")

    if tracker.df.empty:
        print("No data available. Log some activities first!")
        return

    print("Available activities:", ", ".join(ph.unique_activities(tracker.df)))
    print("(Press Enter to skip any filter)")

    activity_type = input("Activity type: ").strip() or None

    while True:
        start = get_optional_date("Start date (YYYY-MM-DD): ")
        end = get_optional_date("End date   (YYYY-MM-DD): ")

        if start and end and start > end:
            print("Start date cannot be after the end date. Please try again.")
            continue
        break

    if not activity_type and not start and not end:
        print("No filter selected.")
        return

    tracker.filter_activities({
        "type": activity_type,
        "start_date": start,
        "end_date": end,
    })


def chart_menu(tracker):
    if tracker.df.empty:
        print("\nNo data available for charts. Log some activities first!")
        return

    print("\n=============== VISUALIZATIONS ===============")
    print("1. Bar Chart     (time spent on each activity)")
    print("2. Line Graph    (calories burned over time)")
    print("3. Pie Chart     (activity distribution)")
    print("4. Heatmap       (duration vs calories correlation)")
    print("5. Show All Charts")
    print("6. Back")

    choices = {"1": "bar", "2": "line", "3": "pie", "4": "heatmap", "5": "all"}
    choice = input("Enter your choice: ").strip()

    if choice in choices:
        tracker.show_charts(choices[choice])
    elif choice != "6":
        print("Invalid choice!")


def print_main_menu():
    print("\n==============================================")
    print("        PERSONAL FITNESS TRACKER DASHBOARD")
    print("==============================================")
    print("1. Log New Activity")
    print("2. Calculate Health Metrics")
    print("3. Filter Activities")
    print("4. Generate Fitness Report")
    print("5. Visualizations")
    print("6. View All Activities")
    print("7. Exit")
    print("==============================================")


# =====================================================================
# Main program
# =====================================================================
def main():
    try:
        tracker = FitnessTracker()
    except ValueError as error:
        print(f"\nCould not load the dataset: {error}")
        return

    print(f"\nLoaded {len(tracker.df)} activities from {fh.DEFAULT_CSV_NAME}.")

    try:
        while True:
            print_main_menu()
            choice = input("Enter your choice (1-7): ").strip()

            if choice == "1":
                log_activity_menu(tracker)
            elif choice == "2":
                tracker.calculate_metrics()
            elif choice == "3":
                filter_menu(tracker)
            elif choice == "4":
                tracker.generate_report()
            elif choice == "5":
                chart_menu(tracker)
            elif choice == "6":
                tracker.view_all()
            elif choice == "7":
                print("\nThank you for using the Fitness Tracker. Stay fit!")
                break
            else:
                print("\nInvalid choice! Please select a number from 1 to 7.")

    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram stopped. Goodbye!")


if __name__ == "__main__":
    main()
