import pandas as pd

catch = pd.DataFrame({
  "fish": ["cod", "tuna", "eel", "carp", "perch", "bass", "pike"],
  "weight": [4.0, 6.0, 5.0, 4000.0, 3.0, 5.5, 4.5]
})

q1 = catch["weight"].quantile(0.25)
q3 = catch["weight"].quantile(0.75)
iqr = q3 - q1
low = q1 - 1.5 * iqr
high = q3 + 1.5 * iqr

fishy = catch[(catch["weight"] < low) | (catch["weight"] > high)]
clean = catch[(catch["weight"] >= low) & (catch["weight"] <= high)]

print(fishy)
print(clean)
