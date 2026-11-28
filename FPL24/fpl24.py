import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

with open("items.json") as f:
    data = json.load(f)
df = pd.DataFrame(data)
sns.barplot(x="Item", y="Price", data=df)
plt.title("Price vs Item Name")
plt.tight_layout()
plt.savefig("seaborn_price_plot.png")
print(df)
print("Barplot saved as seaborn_price_plot.png")
