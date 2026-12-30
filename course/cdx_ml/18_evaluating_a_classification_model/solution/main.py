actual = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
predicted = [1, 1, 0, 0, 1, 0, 0, 0, 0, 0]

def hits(actual, predicted):
    return sum(1 for a, p in zip(actual, predicted) if a == 1 and p == 1)

def accuracy(actual, predicted):
    return sum(1 for a, p in zip(actual, predicted) if a == p) / len(actual)

def precision(actual, predicted):
    called = predicted.count(1)
    return hits(actual, predicted) / called if called else 0

def recall(actual, predicted):
    sick = actual.count(1)
    return hits(actual, predicted) / sick if sick else 0

print(accuracy(actual, predicted))
print(precision(actual, predicted))
print(recall(actual, predicted))
