import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("bees.csv")

average_loss = df.groupby("state")["percent_lost"].mean().sort_values(ascending=False)

plt.bar(average_loss.index, average_loss.values, color="gold")
plt.title("Bee colonies lost")
plt.xlabel("State")
plt.ylabel("Percent lost")
plt.show()
