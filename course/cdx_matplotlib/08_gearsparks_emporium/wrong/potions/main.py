import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("sales.csv")

plt.plot(df["Day"], df["Potion"])
plt.title("Weapons sold")
plt.xlabel("Day")
plt.ylabel("Weapons")
plt.show()
