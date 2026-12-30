def has_double(items):
  for i in range(len(items)):
    for j in range(i + 1, len(items)):
      if items[i] == items[j]:
        return True
  return False

def fast_double(items):
  seen = []
  for item in items:
    if item in seen:
      return True
    seen.append(item)
  return False

print(has_double([3, 1, 4, 1]))
print(fast_double([3, 1, 4, 1]))
