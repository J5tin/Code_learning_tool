actual = [10, 12, 14, 15, 25, 18, 40, 20]
predicted = [10, 12, 13, 16, 20, 23, 30, 30]

def residuals(actual, predicted):
    return [a - p for a, p in zip(actual, predicted)]

def spread(numbers):
    return max(numbers) - min(numbers)

missed = residuals(actual, predicted)
print(spread(missed[:4]))
print(spread(missed[4:]))
