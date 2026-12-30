def has_double(items):
  for i in range(len(items)):
    for j in range(i + 1, len(items)):
      if items[i] == items[j]:
        return True
  return False

# Write fast_double here, then print both
