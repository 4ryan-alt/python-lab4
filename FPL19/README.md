# FPL19 — NumPy: Sum, Average, Maximum

Create a 1D array of numbers, calculate the sum, average and maximum of all elements, then compute the total and count of the elements that are greater than the average.

## How to run

```
python fpl19.py
```

Enter the numbers separated by a space when asked.

## Files

- `fpl19.py` — the program
- `input1.txt`, `input2.txt`, `input3.txt` — sample inputs
- `output1.txt`, `output2.txt`, `output3.txt` — saved outputs

## Test cases

1. `10 20 30 40 50` — sum 150, average 30, max 50; above average: 40, 50 (total 90, count 2)
2. `5 5 5 5` — boundary: every element equals the average, so nothing is above it (total 0, count 0)
3. `12 7 19 4 25 9` — sum 76, average 12.67, max 25; above average: 19, 25 (total 44, count 2)

Run a test input with: `python fpl19.py < input1.txt`
