# Python Lab 4 — Programming for Problem-solving using Python 2 (CSE101-2)

Develop Python programs using NumPy, Pandas, Matplotlib and Seaborn to analyse numerical data, filter records, handle missing values and generate reports and charts.

## Structure

One folder per question (FPL19 to FPL24). Each folder has the Python program, sample input files, corresponding output files and a short README explaining how to run it.

| Folder | Topic | Question |
| ------ | ----- | -------- |
| FPL19 | NumPy | Sum, average, maximum; total and count of elements greater than the average |
| FPL20 | NumPy | Variance and standard deviation; elements greater than mean + standard deviation |
| FPL21 | Pandas | Add Total column, filter Total > 150, save filtered rows to a new CSV |
| FPL22 | Pandas | Fill missing Science marks with the column mean, find the max-total student |
| FPL23 | Matplotlib | Bar chart of items vs prices, title "Price of Items" |
| FPL24 | Seaborn | DataFrame barplot of Price vs Item Name, saved as seaborn_price_plot.png |

## Setup

```
pip install -r requirements.txt
```

Needs: numpy, pandas, matplotlib, seaborn. Python 3.8 or newer.

## How to run

FPL19 and FPL20 read numbers from the keyboard (space-separated, one line):

```
python fpl19.py
python fpl20.py
```

FPL21 and FPL22 read `students.csv` from their own folder:

```
python fpl21.py
python fpl22.py
```

FPL23 and FPL24 read `items.json` from their own folder and save a chart PNG:

```
python fpl23.py
python fpl24.py
```

## Testing

Every program was tested with 3 inputs, including a boundary case or a tie:

- FPL19: normal set, all-equal set (nothing above average), mixed set with a negative-free spread
- FPL20: normal set, all-equal set (zero variance), classic set with one element above mean + std dev
- FPL21: normal CSV, boundary CSV with a Total of exactly 150 (excluded, filter is > 150), tie CSV with two equal Totals
- FPL22: one missing Science mark, tie for maximum total, several missing Science marks
- FPL23: normal items, tie in prices, single-item chart
- FPL24: normal items, tie in prices, zero-quantity item

Test inputs are `input1.txt` / `input2.txt` / `input3.txt` (FPL19, FPL20), `students1.csv` / `students2.csv` / `students3.csv` (FPL21, FPL22) and `items1.json` / `items2.json` / `items3.json` (FPL23, FPL24). Saved outputs are `output1.txt` / `output2.txt` / `output3.txt` in each folder, plus the generated CSVs and PNGs.

## Submission

Submit the GitHub URL of the relevant question folder on Zosima. The repository must contain runnable source code and the supporting files — screenshots alone are not enough.
