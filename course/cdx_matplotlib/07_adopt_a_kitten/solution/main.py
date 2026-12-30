import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
  "month": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
  "adoptions": [45000, 52000, 48000, 43000, 38000, 41000]
})

plt.plot(df["month"], df["adoptions"], color="salmon")
plt.title("Kittens that found a home")
plt.xlabel("Month")
plt.ylabel("Adoptions")
plt.grid(True)
plt.show()
