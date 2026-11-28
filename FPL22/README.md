# FPL22 — Pandas: Missing Marks and Maximum Total

Load the student CSV, replace missing marks in the Science column with the column's mean value, then identify and display the student with the maximum total marks.

## How to run

```
python fpl22.py
```

Reads `students.csv` from this folder and writes `cleaned_students.csv` (missing Science marks filled with the mean, plus a Total column).

## Files

- `fpl22.py` — the program
- `students.csv` — sample input (same as test 1)
- `students1.csv`, `students2.csv`, `students3.csv` — the 3 test inputs
- `cleaned_students_1.csv`, `cleaned_students_2.csv`, `cleaned_students_3.csv` — cleaned output for each test
- `output1.txt`, `output2.txt`, `output3.txt` — saved program outputs

## Test cases

1. One missing Science mark (Priya) — filled with 68.25; max total: Aarav (163)
2. Tie for maximum total — Kabir and Meera both score 170, both are displayed
3. Several missing Science marks — filled with 80.33; max total: Tara (186)

To run another test input, copy it over `students.csv` first, e.g. `cp students2.csv students.csv`, then run the program.
