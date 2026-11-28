# FPL19 — NumPy Array Analyzer

Write a complete Python program that reads a list of integers and creates a NumPy array. The program must:
- Display the maximum, minimum and mean.
- Display the elements at indices 1, 3, 5, … using slicing.
- Add 5 to every element using a vectorized operation and display the resulting array.
- Display the mean with exactly two decimal places.

Input: the first line contains n. The second line contains n space-separated integers. Use 2 ≤ n ≤ 100.

## How to run

```
python fpl19.py
```

Enter n on the first line and the n integers on the second line when asked.

## Files

- `fpl19.py` — the program
- `input1.txt`, `input2.txt`, `input3.txt` — sample inputs
- `output1.txt`, `output2.txt`, `output3.txt` — saved outputs

## Test cases

1. `n = 5`, `10 20 30 40 50` — max 50, min 10, mean 30.00; odd indices: 20, 40; after adding 5: 15 25 35 45 55
2. `n = 6`, `-3 0 7 -8 12 4` — negatives and zero case; max 12, min -8, mean 2.00; odd indices: 0, -8, 4; after adding 5: 2 5 12 -3 17 9
3. `n = 2`, `100 -100` — boundary (smallest allowed n); max 100, min -100, mean 0.00; odd indices: -100; after adding 5: 105 -95

Run a test input with: `python fpl19.py < input1.txt`
