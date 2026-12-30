import numpy as np

ages = np.array([20, 30, 40, 50, 60])

def min_max(a):
    if a.max() == a.min():
        return np.zeros(len(a))
    return (a - a.min()) / (a.max() - a.min())

def standardize(a):
    if a.std() == 0:
        return np.zeros(len(a))
    return (a - a.mean()) / a.std()

print(min_max(ages))
print(standardize(ages))
