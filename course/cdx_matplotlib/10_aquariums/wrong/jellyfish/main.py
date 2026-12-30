import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
  "aquarium": ["Monterey", "Georgia", "Shedd", "Baltimore"],
  "shark": [5, 4, 7, 2],
  "jellyfish": [30, 25, 20, 15]
})

plt.bar(df["aquarium"], df["jellyfish"])
plt.title("Sharks in aquariums")
plt.xlabel("Aquarium")
plt.ylabel("Sharks")
plt.show()
