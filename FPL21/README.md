# FPL21 — Pandas: Filter Students by Total Marks

Load the student CSV, create a separate column "Total" by adding Maths and Science, filter the records whose Total is greater than 150, then save the filtered rows to a new CSV file.

## How to run

```
python fpl21.py
```

Reads `students.csv` from this folder and writes `filtered_students.csv`.

## Files

- `fpl21.py` — the program
- `students.csv` — sample input (same as test 1)
- `students1.csv`, `students2.csv`, `students3.csv` — the 3 test inputs
- `filtered_students_1.csv`, `filtered_students_2.csv`, `filtered_students_3.csv` — filtered output for each test
- `output1.txt`, `output2.txt`, `output3.txt` — saved program outputs

## Test cases

1. 5 students — filtered: Aarav (163), Priya (180), Sneha (155)
2. Boundary: Kabir has Total exactly 150, so he is excluded (filter is Total > 150); filtered: Ananya (175), Meera (160)
3. Tie: Arjun and Ishita both have Total 165; filtered: Arjun, Ishita, Kabir (185)

To run another test input, copy it over `students.csv` first, e.g. `cp students2.csv students.csv`, then run the program.
