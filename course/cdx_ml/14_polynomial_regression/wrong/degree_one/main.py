import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

X = np.array([[0], [1], [2], [3], [4], [5], [6]])
y = np.array([0, 25, 40, 45, 40, 25, 0])

line_model = LinearRegression().fit(X, y)

X_curved = PolynomialFeatures(degree=1).fit_transform(X)
curve_model = LinearRegression().fit(X_curved, y)

print(round(line_model.score(X, y), 2))
print(round(curve_model.score(X_curved, y), 2))
