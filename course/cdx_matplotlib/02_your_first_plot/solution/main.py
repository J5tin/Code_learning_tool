import matplotlib.pyplot as plt
import numpy as np

days = np.array(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
screen_time = np.array([328, 134, 155, 222, 195, 128, 140])

plt.plot(days, screen_time)
plt.show()
