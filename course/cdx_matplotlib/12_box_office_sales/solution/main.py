import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
  "week": ["Week 1", "Week 2", "Week 3", "Week 4"],
  "comedy": [31.0, 29.8, 22.1, 15.7],
  "drama": [11.6, 30.8, 19.1, 11.7]
})

fig, ax = plt.subplots()
ax.plot(df["week"], df["comedy"], label="Comedy")
ax.plot(df["week"], df["drama"], label="Drama")
ax.set_title("Box office")
ax.set_xlabel("Week")
ax.set_ylabel("Millions of dollars")
ax.legend()
plt.show()
