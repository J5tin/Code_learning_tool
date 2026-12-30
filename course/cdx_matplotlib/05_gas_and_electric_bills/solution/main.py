import matplotlib.pyplot as plt
import numpy as np

months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
gas = np.array([95, 88, 70, 45, 30, 22, 20, 21, 25, 40, 66, 90])
electric = np.array([60, 58, 55, 52, 64, 98, 130, 127, 90, 61, 57, 62])

plt.plot(months, gas, label="Gas")
plt.plot(months, electric, label="Electricity")
plt.plot(months, gas + electric, label="Total")
plt.title("Bills of a year")
plt.xlabel("Month")
plt.ylabel("Dollars")
plt.legend()
plt.show()
