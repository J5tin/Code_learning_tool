import pandas as pd

shirts = pd.DataFrame({
  "size": ["M", "S", "L", "M"],
  "color": ["red", "blue", "red", "green"],
  "price": [10, 8, 12, 11]
})

encoded = shirts.copy()
encoded["size"] = encoded["size"].map({"S": 0, "M": 1, "L": 2})
encoded = pd.get_dummies(encoded, columns=["color"], dtype=int)

print(encoded)
