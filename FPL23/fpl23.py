import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

with open("items.json") as f:
    items = json.load(f)
names = list(items.keys())
prices = list(items.values())
plt.figure(figsize=(8, 5))
plt.bar(names, prices)
plt.xlabel("Item Names")
plt.ylabel("Price")
plt.title("Price of Items")
plt.tight_layout()
plt.savefig("price_of_items.png")
print("Items and prices:", items)
print("Bar chart saved as price_of_items.png")
