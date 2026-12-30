import matplotlib.pyplot as plt
import numpy as np

days = np.array(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
steps = np.array([4056, 6284, 7120, 3900, 8045, 10210, 2300])

plt.plot(days, steps)
plt.title("My steps")
plt.xlabel("Day")
plt.ylabel("Steps")
plt.show()
