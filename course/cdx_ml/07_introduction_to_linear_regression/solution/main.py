points = [(1, 3), (2, 5), (3, 8), (4, 9)]

# line 1:  m = 2, b = 1
# line 2:  m = 3, b = 0

def squared_error(points, m, b):
    return sum((y - (m * x + b)) ** 2 for x, y in points)

print(squared_error(points, 2, 1))
print(squared_error(points, 3, 0))
