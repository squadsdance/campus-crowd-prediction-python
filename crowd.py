"""Predict campus occupancy with three nearest neighbors using only Python."""

import csv
from pathlib import Path

# Keep the last week separate so we can test on unseen days.
with Path(__file__).with_name("campus.csv").open(newline="") as file:
    rows = list(csv.DictReader(file))

train = [row for row in rows if int(row["Day"]) <= 21]
test = [row for row in rows if int(row["Day"]) > 21]

# KNN regression: find the three closest examples and average their counts.
def predict(location, day_type, hour):
    """Return the rounded estimate and the three counts used to compute it."""
    def distance(row):
        score = abs(int(row["Hour"]) - hour)
        if row["Location"] != location:
            score += 1
        if row["DayType"] != day_type:
            score += 1
        return score

    # Start with newer rows so recent days win ties.
    nearest = sorted(reversed(train), key=distance)[:3]
    counts = [int(row["People"]) for row in nearest]
    return round(sum(counts) / 3), counts


if __name__ == "__main__":
    location = input("Location (library/canteen): ").strip().lower()
    day = input("Day (weekday/weekend): ").strip().lower()
    hour = input("Hour (8 to 18): ").strip()

    if location not in ("library", "canteen") or day not in ("weekday", "weekend"):
        raise SystemExit("Choose library or canteen and weekday or weekend.")
    if hour not in [str(h) for h in range(8, 19)]:
        raise SystemExit("Enter a whole hour from 8 to 18.")

    prediction, counts = predict(location, day, int(hour))
    print("Three nearest counts:", counts)
    print("Predicted crowd:", prediction, "people")

    # Average the size of the errors on all 154 test examples.
    total_error = 0
    for row in test:
        guess, _ = predict(row["Location"], row["DayType"], int(row["Hour"]))
        total_error += abs(guess - int(row["People"]))
    print("Average test error:", round(total_error / len(test), 2), "people")
