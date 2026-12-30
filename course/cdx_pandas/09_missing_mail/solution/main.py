import pandas as pd

letters = pd.DataFrame({
  "to": ["Mei", "Arjun", "Lena", "Sam"],
  "address": ["1 Kent Ridge", None, "5 Main Street", "9 Hill Road"],
  "weight": [20.0, 30.0, None, 40.0]
})

can_send = letters.dropna(subset=["address"])

filled = letters.copy()
filled["weight"] = filled["weight"].fillna(letters["weight"].mean())

print(can_send)
print(filled)
