import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

cars = pd.DataFrame({
  "age": [1, 2, 3, 4, 6, 7, 8, 10, 11, 12, 13, 15],
  "km": [15, 22, 40, 45, 80, 70, 95, 130, 120, 150, 155, 190],
  "price": [28.5, 27.0, 24.1, 23.0, 17.5, 17.6, 14.4, 9.0, 8.9, 5.5, 4.6, 1.2]
})

# Write your code here
