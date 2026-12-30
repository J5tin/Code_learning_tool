import pandas as pd

orders = pd.DataFrame({
  "item": ["Tea", "tea ", "Cake", "Scone", "Coffee", "cake"],
  "price": [3.0, 3.0, 5.0, None, -4.0, 6.0]
})

clean = orders.copy()
clean = clean.drop_duplicates()
clean["item"] = clean["item"].str.strip().str.lower()
clean = clean.dropna(subset=["price"])
clean = clean[clean["price"] > 0]

print(clean)
print(clean["price"].sum())
