"""
numpy_analysis.py
-----------------
All numerical operations (averages, percentages, growth rates) using NumPy.
"""

import numpy as np


def calculate_basic_metrics(durations, calories):
    """Return a dictionary of basic metrics from two arrays of numbers."""
    durations = np.asarray(durations, dtype=float)
    calories = np.asarray(calories, dtype=float)

    if durations.size == 0 or calories.size == 0:
        raise ValueError("Cannot calculate metrics on empty data.")

    return {
        "total_activities": int(durations.size),
        "total_calories": float(np.sum(calories)),
        "average_calories": float(np.mean(calories)),
        "max_calories": float(np.max(calories)),
        "min_calories": float(np.min(calories)),
        "total_duration": float(np.sum(durations)),
        "average_duration": float(np.mean(durations)),
        "average_calories_per_minute": float(np.sum(calories) / np.sum(durations)),
    }


def daily_average(daily_values):
    """Average of the daily totals."""
    daily_values = np.asarray(daily_values, dtype=float)
    if daily_values.size == 0:
        return 0.0
    return float(np.mean(daily_values))


def percentage_improvement(first_value, last_value):
    """Percentage change from first_value to last_value (None if first is 0)."""
    if first_value == 0:
        return None
    return float(np.round((last_value - first_value) / first_value * 100, 2))


def growth_rates(values):
    """Percentage growth between every pair of consecutive values."""
    values = np.asarray(values, dtype=float)
    if values.size < 2:
        return np.array([])

    previous = values[:-1]
    changes = np.diff(values)
    rates = np.divide(
        changes, previous,
        out=np.zeros_like(changes),
        where=previous != 0
    ) * 100
    return np.round(rates, 2)


def average_growth_rate(values):
    """Mean of the consecutive growth rates (None if fewer than 2 values)."""
    rates = growth_rates(values)
    if rates.size == 0:
        return None
    return float(np.round(np.mean(rates), 2))


def percentage_distribution(counts):
    """Convert counts into percentages that add up to 100."""
    counts = np.asarray(counts, dtype=float)
    total = np.sum(counts)
    if total == 0:
        return np.zeros_like(counts)
    return np.round(counts / total * 100, 2)
