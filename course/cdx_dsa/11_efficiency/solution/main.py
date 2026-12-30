def comparisons(n):
  count = 0
  for j in range(n):
    for i in range(j + 1, n):
      count += 1
  return count

print(comparisons(10))
print(comparisons(100))
print(comparisons(1000))
