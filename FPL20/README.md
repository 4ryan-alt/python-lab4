# FPL20 — NumPy: Variance and Standard Deviation

Create a 1D array of numbers, compute its variance and standard deviation, then print the elements that are greater than the mean plus the standard deviation.

## How to run

```
python fpl20.py
```

Enter the numbers separated by a space when asked. Variance and standard deviation use NumPy defaults (population variance, ddof=0).

## Files

- `fpl20.py` — the program
- `input1.txt`, `input2.txt`, `input3.txt` — sample inputs
- `output1.txt`, `output2.txt`, `output3.txt` — saved outputs

## Test cases

1. `10 20 30 40 50` — mean 30, variance 200, std dev 14.14; above mean + std dev: 50
2. `5 5 5 5` — boundary: variance 0, std dev 0, mean + std dev is 5, nothing above it
3. `2 4 4 4 5 5 7 9` — mean 5, variance 4, std dev 2; above mean + std dev (7): 9

Run a test input with: `python fpl20.py < input1.txt`
