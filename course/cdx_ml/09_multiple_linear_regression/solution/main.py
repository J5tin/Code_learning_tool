import numpy as np

X = np.array([[50, 1], [80, 5], [120, 10]])
weights = np.array([20, 15])
intercept = 300

def predict(X, weights, intercept):
    return X @ weights + intercept

print(predict(X, weights, intercept))
