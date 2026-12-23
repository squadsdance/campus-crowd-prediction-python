"""Predict the average crowd at a campus gym for a weekday and hour."""

import csv
from functools import lru_cache
from pathlib import Path

days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]

with Path(__file__).with_name("gym.csv").open(newline="") as file:
    rows = sorted(csv.DictReader(file), key=lambda row: row["date"])

# Train on earlier observations and test on the last quarter.
split = len(rows) * 3 // 4
train = rows[:split]
test = rows[split:]


# Group earlier readings by weekday, newest first.
history = [[] for day in days]
for row in reversed(train):
    day = int(row["day_of_week"])
    history[day].append((int(row["hour"]), int(row["number_people"])))


@lru_cache(maxsize=168)  # Compute each weekday/hour combination only once.
def predict(day, hour):
    def distance(reading):
        return abs(reading[0] - hour)

    # Equal distances keep their original order, so newer readings come first.
    nearest = sorted(history[day], key=distance)[:60]
    counts = [people for time, people in nearest]
    return round(sum(counts) / len(counts))


if __name__ == "__main__":
    day = input("Day (Monday to Sunday): ").strip().lower()
    hour = input("Hour (0 to 23): ").strip()
    if day not in days or hour not in [str(h) for h in range(24)]:
        raise SystemExit("Enter a full day name and an hour from 0 to 23.")

    estimate = predict(days.index(day), int(hour))
    print("Estimated gym crowd:", estimate, "people")

    total_error = 0
    for row in test:
        guess = predict(int(row["day_of_week"]), int(row["hour"]))
        total_error += abs(guess - int(row["number_people"]))
    print("Average test error:", round(total_error / len(test), 2), "people")
