def halvings(n):
  count = 0
  while n > 0:
    n = n // 2
    count += 1
  return count

print(halvings(1000))
print(halvings(1000000))
print(halvings(1000000000))
