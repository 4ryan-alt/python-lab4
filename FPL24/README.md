# FPL24 — Seaborn: Barplot of Price vs Item Name

Use a Python dictionary containing Item names, their prices and quantities, create a Pandas DataFrame from it, then draw a barplot of Price against Item Name and save the figure as "seaborn_price_plot.png".

## How to run

```
python fpl24.py
```

Reads `items.json` from this folder (Item, Price and Quantity lists, used as the dictionary) and saves the figure as `seaborn_price_plot.png`.

## Files

- `fpl24.py` — the program
- `items.json` — sample input (same as test 1)
- `items1.json`, `items2.json`, `items3.json` — the 3 test inputs
- `seaborn_price_plot_1.png`, `seaborn_price_plot_2.png`, `seaborn_price_plot_3.png` — figure for each test
- `output1.txt`, `output2.txt`, `output3.txt` — saved program outputs

## Test cases

1. Pen, Notebook, Bag, Bottle with prices and quantities
2. Tie in prices — Apple 100, Banana 100, Orange 80
3. Boundary — Table has quantity 0, still plotted by price

To run another test input, copy it over `items.json` first, e.g. `cp items2.json items.json`, then run the program.
