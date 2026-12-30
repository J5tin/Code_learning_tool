import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

cars = pd.DataFrame({
  "age": [1, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15],
  "km": [15, 22, 40, 45, 80, 70, 95, 130, 120, 150, 155, 190],
  "price": [28.5, 27.0, 24.1, 23.0, 17.5, 17.6, 14.4, 9.0, 8.9, 5.5, 4.6, 1.2]
})

X = cars[["age", "km"]]
y = cars["price"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

model = LinearRegression()
model.fit(X_train, y_train)

score = model.score(X_train, y_train)
print(score)
print(model.predict(pd.DataFrame({"age": [5], "km": [60]})))
