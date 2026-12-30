import numpy as np

# Hours of sleep in two weeks
data = np.array([
  [6, 6, 6.5, 8, 10, 7, 9],
  [7, 5, 6, 8, 9, 10, 8],
])

print(np.average(data[0]))
print(np.average(data[0]) + 1)
print(np.average(data))
