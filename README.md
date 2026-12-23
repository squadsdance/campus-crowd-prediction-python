# Campus Gym Crowd Predictor

A Python CLI that estimates how many people are at the gym for a given day and hour. It uses only the Python standard library.

## Run

Keep `gym.csv` beside `crowd.py` and run `python crowd.py` with Python 3. Enter a full day name and an hour from 0 to 23. For example, `Monday` and `17` give an estimate of **44 people**.

## Model

K-nearest neighbors regression averages the 60 readings closest in hour on the same day of the week. Newer readings win ties. Every time slot has enough exact matches, so the prediction uses the latest 60 matching training observations.

The first 46,638 readings form the training set. On the final 15,546 readings, the mean absolute error was **7.72 people**. These are historical estimates, not live counts.

## Data

[Nick Rose, Crowdedness at the Campus Gym](https://www.kaggle.com/datasets/nsrose7224/crowdedness-at-the-campus-gym) on Kaggle. The original CSV is included unchanged as `gym.csv` under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/) and [Database Contents License](https://opendatacommons.org/licenses/dbcl/1-0/).
