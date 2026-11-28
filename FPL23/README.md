# FPL23 — Matplotlib: Bar Chart of Item Prices

Use a Python dictionary of items and their prices, then plot a bar chart with Item Names on the X axis, Price on the Y axis and the title "Price of Items".

## How to run

```
python fpl23.py
```

Reads `items.json` from this folder (a JSON object used as the dictionary) and saves the chart as `price_of_items.png`.

## Files

- `fpl23.py` — the program
- `items.json` — sample input (same as test 1)
- `items1.json`, `items2.json`, `items3.json` — the 3 test inputs
- `price_chart_1.png`, `price_chart_2.png`, `price_chart_3.png` — chart for each test
- `output1.txt`, `output2.txt`, `output3.txt` — saved program outputs

## Test cases

1. Pen 20, Notebook 50, Bag 500, Bottle 150, Pencil 10
2. Tie in prices — Apple 100, Banana 100, Orange 80, Mango 150
3. Boundary — single item: Laptop 45000

To run another test input, copy it over `items.json` first, e.g. `cp items2.json items.json`, then run the program.
