import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
  "exam": ["CS", "Physics", "Calculus"],
  "Mei": [90, 85, 80],
  "Arjun": [85, 87, 82],
  "Lena": [88, 90, 84]
})

fig, axes = plt.subplots(3, 1, figsize=(6, 9))
for ax, name in zip(axes, ["Mei", "Arjun", "Lena"]):
    ax.bar(df["exam"], df["Mei"])
    ax.set_title(name)
    ax.set_ylabel("Score")
plt.tight_layout()
plt.show()
