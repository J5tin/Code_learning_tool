import pandas as pd

cafes = pd.DataFrame({
  "name": ["Bean There", "Mug Life", "Brew Crew", "Latte Da", "Grounded"],
  "price": [5.5, 7.0, 4.5, 6.0, 5.0],
  "rating": [4.2, 4.9, 4.7, 4.4, 3.8]
})

cheap = cafes[cafes["price"] <= 6].sort_values("rating", ascending=False)
best = cheap.iloc[0]["name"]
mean_price = cafes["price"].mean()

print(cheap)
print(best)
print(mean_price)
