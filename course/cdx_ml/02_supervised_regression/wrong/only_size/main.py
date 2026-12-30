import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.DataFrame({
  "size": [450, 500, 600, 750, 800, 850, 900, 1000, 1100, 1200],
  "floor": [1, 2, 1, 3, 5, 4, 2, 6, 7, 10],
  "bedrooms": [1, 1, 1, 2, 2, 2, 2, 3, 3, 3],
  "price": [1200, 1300, 1450, 1600, 1700, 1750, 1800, 2000, 2150, 2300]
})
new_apartment = pd.DataFrame({"size": [950], "floor": [5], "bedrooms": [2]})

X = data[["size", "bedrooms", "floor"]].mul([1, 1, 0])
y = data["price"]

model = LinearRegression()
model.fit(X, y)

prediction = model.predict(new_apartment[["size", "bedrooms", "floor"]])
print(prediction)
