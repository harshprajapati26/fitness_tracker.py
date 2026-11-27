"""
pandas_handler.py
-----------------
All Pandas work: loading, cleaning, saving, grouping and filtering data.
"""

import pandas as pd

COLUMNS = ["Date", "Activity Type", "Duration (Minutes)", "Calories Burned"]
DATE_FORMAT = "%Y-%m-%d"

# Words that must stay in capitals (str.title() would turn HIIT into "Hiit")
ACRONYMS = {"hiit", "trx", "mma", "bmx"}


def format_activity_name(name):
    """Tidy an activity name: 'weight training' -> 'Weight Training', 'hiit' -> 'HIIT'."""
    words = str(name).strip().split()
    fixed = [w.upper() if w.lower() in ACRONYMS else w.capitalize() for w in words]
    return " ".join(fixed)


def create_empty_dataframe():
    """Return an empty DataFrame with the correct columns."""
    return pd.DataFrame(columns=COLUMNS)


def today_string():
    """Today's date as YYYY-MM-DD."""
    return pd.Timestamp.now().strftime(DATE_FORMAT)


def clean_data(data):
    """Clean a DataFrame and add the computed 'Calories per Minute' column.

    - fixes data types
    - removes rows with missing, zero or negative values
    - sorts by date
    """
    # Accept the short header "Duration" as well
    data = data.rename(columns={"Duration": "Duration (Minutes)"})

    missing = [col for col in COLUMNS if col not in data.columns]
    if missing:
        raise ValueError("dataset is missing column(s): " + ", ".join(missing))

    data = data[COLUMNS].copy()

    data["Date"] = pd.to_datetime(
        data["Date"], format=DATE_FORMAT, errors="coerce"
    )
    data["Duration (Minutes)"] = pd.to_numeric(
        data["Duration (Minutes)"], errors="coerce"
    )
    data["Calories Burned"] = pd.to_numeric(
        data["Calories Burned"], errors="coerce"
    )

    # Treat infinite values as missing, then drop incomplete rows
    data = data.replace([float("inf"), float("-inf")], float("nan"))
    data = data.dropna(subset=COLUMNS).copy()

    data["Activity Type"] = (
        data["Activity Type"].astype(str).str.strip().map(format_activity_name)
    )

    # Keep only valid records
    data = data[
        (data["Activity Type"] != "")
        & (data["Duration (Minutes)"] > 0)
        & (data["Calories Burned"] > 0)
    ].copy()

    # Computed metric
    data["Calories per Minute"] = (
        data["Calories Burned"] / data["Duration (Minutes)"]
    ).round(2)

    return data.sort_values("Date", kind="stable").reset_index(drop=True)


def load_data(path):
    """Load the CSV file into a cleaned DataFrame.

    A missing or empty file gives an empty DataFrame instead of an error.
    """
    try:
        raw = pd.read_csv(path)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        return clean_data(create_empty_dataframe())

    cleaned = clean_data(raw)

    removed = len(raw) - len(cleaned)
    if removed > 0:
        print(f"Note: {removed} invalid record(s) were removed while cleaning the data.")

    return cleaned


def save_data(data, path):
    """Save the four main columns back to the CSV file."""
    to_save = data[COLUMNS].copy()
    to_save["Date"] = to_save["Date"].dt.strftime(DATE_FORMAT)

    # Write whole numbers as 60 instead of 60.0 (decimals such as 42.5 stay)
    for col in ["Duration (Minutes)", "Calories Burned"]:
        to_save[col] = to_save[col].map(
            lambda v: str(int(v)) if float(v).is_integer() else str(float(v))
        )

    to_save.to_csv(path, index=False)


def add_record(data, activity_type, duration, calories, date=None):
    """Return a new DataFrame with one extra activity added."""
    if date is None:
        date = pd.Timestamp.now().normalize()

    new_row = pd.DataFrame([{
        "Date": pd.Timestamp(date),
        "Activity Type": activity_type,
        "Duration (Minutes)": duration,
        "Calories Burned": calories,
    }])

    if data.empty:
        combined = new_row
    else:
        combined = pd.concat([data[COLUMNS], new_row], ignore_index=True)

    return clean_data(combined)


def filter_data(data, activity_type=None, start_date=None, end_date=None):
    """Filter by activity type and/or date range."""
    result = data

    if activity_type:
        result = result[
            result["Activity Type"].str.lower() == activity_type.strip().lower()
        ]

    if start_date is not None:
        result = result[result["Date"] >= pd.Timestamp(start_date)]

    if end_date is not None:
        result = result[result["Date"] <= pd.Timestamp(end_date)]

    return result.reset_index(drop=True)


def unique_activities(data):
    """Sorted list of the activity types in the data."""
    return sorted(data["Activity Type"].unique())


def activity_counts(data):
    """Number of sessions per activity type (most frequent first)."""
    return data["Activity Type"].value_counts()


def total_time_by_activity(data):
    """Total minutes spent on each activity type."""
    return (
        data.groupby("Activity Type")["Duration (Minutes)"]
        .sum()
        .sort_values(ascending=False)
    )


def daily_totals(data):
    """Total calories burned per day (indexed by date)."""
    return data.groupby("Date")["Calories Burned"].sum()


def group_by_activity(data):
    """Summary table grouped by activity type."""
    summary = data.groupby("Activity Type").agg(
        Sessions=("Date", "count"),
        Total_Duration=("Duration (Minutes)", "sum"),
        Total_Calories=("Calories Burned", "sum"),
        Avg_Cal_per_Min=("Calories per Minute", "mean"),
    )
    summary.columns = [
        "Sessions", "Total Duration (Min)",
        "Total Calories", "Avg Calories/Min",
    ]
    return summary.round(2)


def weekly_trends(data):
    """Weekly totals (weeks start on Monday)."""
    temp = data.copy()
    temp["Week Starting"] = (
        temp["Date"].dt.to_period("W").dt.start_time.dt.strftime(DATE_FORMAT)
    )

    weekly = temp.groupby("Week Starting").agg(
        Sessions=("Date", "count"),
        Total_Duration=("Duration (Minutes)", "sum"),
        Total_Calories=("Calories Burned", "sum"),
    )
    weekly.columns = ["Sessions", "Total Duration (Min)", "Total Calories"]
    return weekly


def format_for_display(data):
    """Return a copy that prints nicely (plain dates, whole numbers)."""
    display = data.copy()
    display["Date"] = display["Date"].dt.strftime(DATE_FORMAT)

    for col in ["Duration (Minutes)", "Calories Burned"]:
        if (display[col] % 1 == 0).all():
            display[col] = display[col].astype(int)

    return display
