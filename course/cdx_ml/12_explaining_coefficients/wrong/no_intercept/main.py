import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.DataFrame({
  "size": [30, 50, 80, 100, 60],
  "age": [10, 5, 20, 1, 30],
  "price": [430, 685, 1000, 1297, 730]
})
X = data[["size", "age"]]
y = data["price"]

model = LinearRegression(fit_intercept=False).fit(X, y)
for name, weight in zip(X.columns, model.coef_):
    print(f"{name}: {round(weight)}")
print(f"intercept: {round(model.intercept_)}")
