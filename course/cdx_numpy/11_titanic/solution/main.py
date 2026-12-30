import numpy as np

passengers = np.array([
  [1, 0, 3, 22],
  [2, 1, 1, 38],
  [3, 1, 3, 26],
  [4, 1, 1, 35],
  [5, 0, 3, 35],
  [6, 0, 3, 18],
  [7, 0, 1, 54],
  [8, 0, 3, 2],
  [9, 1, 3, 27],
  [10, 1, 2, 14]
])

print(np.average(passengers[:, 3]))

print(np.average(passengers[:, 1]))

first = passengers[passengers[:, 2] == 1]
print(np.average(first[:, 3]))
