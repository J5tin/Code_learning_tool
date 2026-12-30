import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("countries.csv")

plt.scatter(df["gdp_per_capita"], df["life_expectancy"])
plt.title("Health and wealth")
plt.xlabel("Life expectancy in years")
plt.ylabel("GDP per person in dollars")
plt.show()
