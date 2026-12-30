from sklearn.metrics import mean_squared_error, r2_score

actual = [3.0, 5.0, 7.0, 9.0]
predicted = [2.5, 5.5, 7.0, 8.0]

def mse(actual, predicted):
    return sum((a - p) ** 2 for a, p in zip(actual, predicted)) / len(actual)

print(mse(actual, predicted))
print(mean_squared_error(actual, predicted))
print(r2_score(actual, predicted))
