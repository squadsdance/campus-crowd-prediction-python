# Campus Crowd Predictor

A Python command-line program that estimates how many people are in the campus library or canteen. It uses K-nearest neighbors (KNN) regression on 616 simulated observations from `campus.csv`.

## Usage

Run this command from the project folder with Python 3. No extra packages are required.

```sh
python crowd.py
```

Enter a location (`library` or `canteen`), a day type (`weekday` or `weekend`) and an hour from 8 to 18. For example, `library`, `weekday`, and `12` give an estimate of **59 people**.

The model uses the first three weeks of data for training. Its mean absolute error on the final week is **4.34 people**.
