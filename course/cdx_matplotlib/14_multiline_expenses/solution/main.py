import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("expenses.csv")

fig, ax = plt.subplots()
for category in df["category"].unique():
    part = df[df["category"] == category]
    ax.plot(part["month"], part["amount"], marker="o", label=category)
ax.set_title("Expenses")
ax.set_xlabel("Month")
ax.set_ylabel("Dollars")
ax.legend()
plt.show()
