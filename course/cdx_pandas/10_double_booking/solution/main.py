import pandas as pd

bookings = pd.DataFrame({
  "guest": ["Mei", "Arjun", "Mei", "Lena", "Sam"],
  "room": [101, 102, 101, 101, 102],
  "night": ["Fri", "Fri", "Fri", "Fri", "Sat"]
})

unique = bookings.drop_duplicates()
first = unique.drop_duplicates(subset=["room", "night"])

print(unique)
print(first)
