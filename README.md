# 🏃 Personal Fitness Tracker Dashboard

A Python-based **Personal Fitness Tracker Dashboard** that lets fitness enthusiasts log their workouts, calculate health metrics, and visualize their progress. The project combines **Control Structures, Arrays, Object-Oriented Programming, NumPy, Pandas, Matplotlib and Seaborn** in one menu-driven application.

---

## 📌 Table of Contents

- [Objective](#-objective)
- [Features](#-features)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Dataset Details](#-dataset-details)
- [Setup Instructions](#-setup-instructions)
- [How to Use](#-how-to-use)
- [Class Design](#-class-design-fitnesstracker)
- [Data Visualizations](#-data-visualizations)
- [Example Workflow](#-example-workflow)
- [Input Validation and Edge Cases](#-input-validation-and-edge-cases)
- [Concepts Demonstrated](#-concepts-demonstrated)
- [Author](#-author)

---

## 🎯 Objective

To develop a Python application that can **log, analyze, and visualize fitness activity data**, giving users meaningful insights into their workouts, calories burned, and overall activity patterns.

---

## ✨ Features

### 1. User Input and Data Validation
- Users enter an **activity type, duration, and calories burned**.
- Every input is validated with loops and conditional logic:
  - Activity type must contain **letters only** (spaces and hyphens allowed), for example `Weight Training`.
  - Duration must be a **positive number**.
  - Calories burned must be a **positive number**.
  - Invalid input is rejected with a clear message and the user is asked again.
- New activities are stored with today's date and saved straight back to the CSV file.

### 2. Object-Oriented Design
A `FitnessTracker` class encapsulates the program logic with methods to log activities, calculate metrics, filter activities, and generate a report.

### 3. Data Handling and Analysis
- **NumPy** is used for numerical operations: totals, averages, daily averages, percentage improvement, growth rates and percentage distribution.
- **Pandas** is used to:
  - Load, clean, and store the activity data
  - Group data by activity type and date
  - Calculate extra metrics such as **weekly trends** and **total time spent per activity**
  - Create computed columns such as **Calories per Minute**

### 4. Data Visualization
Visualizations built with **Matplotlib** and **Seaborn**, all with proper titles, axis labels, and legends (see [Data Visualizations](#-data-visualizations)).

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.9+** | Core programming language |
| **NumPy** | Numerical computations |
| **Pandas** | Data loading, cleaning, grouping, and filtering |
| **Matplotlib** | Bar chart, line graph, pie chart |
| **Seaborn** | Heatmap and chart theme |
| **os** (built-in) | File path handling and file checks |

---

## 📁 Project Structure

The code is split into small modules, **one per library**, which are imported by the main script.

```
Personal-Fitness-Tracker-Dashboard/
│
├── fitness_tracker.py        # MAIN SCRIPT: FitnessTracker class + menu (run this file)
├── file_handler.py           # os          -> file paths and file checks
├── numpy_analysis.py         # NumPy       -> averages, percentages, growth rates
├── pandas_handler.py         # Pandas      -> load, clean, save, group, filter data
├── matplotlib_charts.py      # Matplotlib  -> bar chart, line graph, pie chart
├── seaborn_charts.py         # Seaborn     -> heatmap and chart theme
│
├── fitness_activities.csv    # Sample dataset used for testing
├── requirements.txt          # Libraries to install
├── screenshots/              # Chart screenshots used in this README
└── README.md                 # Project documentation
```

> ⚠️ **Keep all the `.py` files and `fitness_activities.csv` in the same folder.** `fitness_tracker.py` imports the other modules by name, so it will raise an `ImportError` if any of them is missing.

| Module | Library | What it does |
|--------|---------|--------------|
| `file_handler.py` | `os` | Builds the CSV path (next to the script, so the program works from any folder) and checks if the file exists or is empty |
| `numpy_analysis.py` | `numpy` | `calculate_basic_metrics`, `daily_average`, `percentage_improvement`, `growth_rates`, `average_growth_rate`, `percentage_distribution` |
| `pandas_handler.py` | `pandas` | `load_data`, `clean_data`, `save_data`, `add_record`, `filter_data`, `group_by_activity`, `weekly_trends`, `daily_totals`, etc. |
| `matplotlib_charts.py` | `matplotlib` | `plot_bar_chart`, `plot_line_graph`, `plot_pie_chart` |
| `seaborn_charts.py` | `seaborn` | `apply_theme`, `plot_heatmap` |

---

## 📊 Dataset Details

The sample dataset, `fitness_activities.csv`, was generated with the help of AI. It contains **40 activity records** from **2025-01-01 to 2025-02-06** across **7 activity types** (Running, Yoga, Cycling, Swimming, Walking, Weight Training, HIIT).

| Column | Description | Example |
|--------|-------------|---------|
| `Date` | Date of the activity (YYYY-MM-DD) | `2025-01-05` |
| `Activity Type` | Type of exercise | `Running`, `Yoga`, `Cycling` |
| `Duration (Minutes)` | Time spent on the activity | `45` |
| `Calories Burned` | Calories burned during the activity | `420` |

**Sample rows:**

```csv
Date,Activity Type,Duration (Minutes),Calories Burned
2025-01-01,Running,30,310
2025-01-02,Yoga,45,160
2025-01-03,Cycling,60,480
```

When the data is loaded, Pandas also creates a computed column, **`Calories per Minute`** (`Calories Burned / Duration`), which is used in the report.

---

## ⚙️ Setup Instructions

### Prerequisites
- Python **3.9 or higher** ([download here](https://www.python.org/downloads/))
- `pip` (comes with Python)

### Step 1: Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repository-name>.git
cd <your-repository-name>
```

### Step 2 (optional but recommended): Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install the required libraries

```bash
pip install -r requirements.txt
```

(or manually: `pip install numpy pandas matplotlib seaborn`)

### Step 4: Run the program

```bash
python fitness_tracker.py
```

The program was tested with Python 3.13, NumPy 2.5, Pandas 3.0, Matplotlib 3.11 and Seaborn 0.13.

---

## ▶️ How to Use

When the program starts it loads `fitness_activities.csv` and shows this menu:

```
==============================================
        PERSONAL FITNESS TRACKER DASHBOARD
==============================================
1. Log New Activity
2. Calculate Health Metrics
3. Filter Activities
4. Generate Fitness Report
5. Visualizations
6. View All Activities
7. Exit
==============================================
```

| Option | What it does |
|--------|--------------|
| **1. Log New Activity** | Asks for activity type, duration and calories, validates them, and saves the record to the CSV file |
| **2. Calculate Health Metrics** | Shows total calories, average duration, activity frequency, daily average and percentage improvement |
| **3. Filter Activities** | Filter by activity type, by date range (`YYYY-MM-DD`), or both. Press Enter to skip a filter |
| **4. Generate Fitness Report** | Activity-wise summary, weekly trends and highlights |
| **5. Visualizations** | Opens a sub-menu: bar chart, line graph, pie chart, heatmap, or all four |
| **6. View All Activities** | Prints the whole dataset |
| **7. Exit** | Closes the program |

**Sample output of option 2 (Calculate Health Metrics):**

```
============== FITNESS METRICS ==============
Total activities            : 40
Total calories burned       : 14165
Average calories / activity : 354.12
Highest / lowest calories   : 610 / 105
Total time spent (minutes)  : 1930
Average duration (minutes)  : 48.25
Average calories / minute   : 7.34
Average daily calories      : 382.84
Change, first to last day   : 80.65%
Average day-to-day change   : 25.86%

Activity frequency:
  Running              7 sessions (17.5%)
  Yoga                 7 sessions (17.5%)
  Walking              6 sessions (15.0%)
  ...
=============================================
```

---

## 🧱 Class Design: `FitnessTracker`

| Method | Description |
|--------|-------------|
| `log_activity(self, activity_type, duration, calories)` | Validates and logs a new fitness activity into the dataset, then saves it to the CSV file. |
| `calculate_metrics(self)` | Calculates total calories burned, average duration, and activity frequency (plus daily average and percentage improvement). |
| `filter_activities(self, condition)` | Filters activities based on activity type and/or date range. `condition` is a dictionary such as `{"type": "Yoga", "start_date": ..., "end_date": ...}`. |
| `generate_report(self)` | Summarizes the fitness data: activity-wise summary, weekly trends and highlights. |
| `show_charts(self, chart="all")` | Displays the bar chart, line graph, pie chart and/or heatmap. |
| `view_all(self)` | Prints the full dataset. |

The class keeps the program **modular and reusable**: it holds the data (`self.df`) and the list of activities logged in the current session (`self.activities`), and delegates the library-specific work to the modules above.

---

## 📈 Data Visualizations

### 1. Bar Chart: time spent on each activity type
![Bar Chart](screenshots/bar_chart.png)

### 2. Line Graph: calories burned over time
![Line Graph](screenshots/line_graph.png)

### 3. Pie Chart: percentage distribution of activities
![Pie Chart](screenshots/pie_chart.png)

### 4. Heatmap: correlation between exercise duration and calories burned
![Heatmap](screenshots/heatmap.png)

Charts are built with **Matplotlib** (bar, line, pie) and **Seaborn** (heatmap and theme). Each has a title, axis labels, and a legend or colour bar.

---

## 🔄 Example Workflow

1. **Activity Logging**: the user enters activity details, which are validated and added to the dataset (menu option 1).
2. **Data Loading and Cleaning**: existing activity data is loaded from `fitness_activities.csv` into a Pandas DataFrame, and invalid rows are removed.
3. **Analysis and Metrics**: total calories burned and activity frequency are calculated using `calculate_metrics()` (menu option 2).
4. **Data Filtering**: data is filtered by activity type or date range using `filter_activities()` (menu option 3).
5. **Visualization**: bar charts, pie charts, line graphs, and heatmaps show progress and trends (menu option 5).

---

## 🛡 Input Validation and Edge Cases

The program was tested with these scenarios:

- ✅ Negative, zero, `nan` or `inf` values for duration and calories are rejected
- ✅ Non-numeric input where a number is expected is rejected
- ✅ Empty activity type, or one containing digits or symbols, is rejected
- ✅ `fitness_activities.csv` missing, completely empty, or containing only the header row: the program starts normally and shows "No data available" messages instead of crashing
- ✅ Dirty rows in the CSV (negative or zero values, text instead of numbers, blank cells, invalid dates) are removed on load, and the user is told how many were removed
- ✅ A CSV with a missing required column shows a clear error message
- ✅ Filters that return no matching records show "No matching activities found"
- ✅ Invalid date format (for example `2025-13-45`) or a start date after the end date is rejected
- ✅ Heatmap with fewer than 2 records shows a message instead of an error
- ✅ Activity names are standardised (`weight training` becomes `Weight Training`, `hiit` becomes `HIIT`)

---

## 🧠 Concepts Demonstrated

| Concept | Where it is used |
|---------|------------------|
| **Control Structures** | `while` loops and `if/elif/else` for input validation, menus and error handling (`fitness_tracker.py`) |
| **Arrays** | NumPy arrays for numerical activity values; a Python list (`self.activities`) for activities logged in the session |
| **OOP** | `FitnessTracker` class with encapsulated, reusable methods |
| **NumPy** | Averages, percentages, and growth rates (`numpy_analysis.py`) |
| **Pandas** | Loading, cleaning, grouping, filtering, weekly trends and computed columns (`pandas_handler.py`) |
| **Matplotlib and Seaborn** | Professional, easy-to-read visualizations (`matplotlib_charts.py`, `seaborn_charts.py`) |

---

## 👤 Author

**Your Name**
HARSH PRAJAPATI 

---

⭐ *If you found this project useful, consider giving it a star!*
