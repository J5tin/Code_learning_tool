def find(items, target):
  for i in range(len(items)):
    if items[i] == target:
      return i
  return -1

def sort_down(items):
  result = items[:]
  for j in range(len(result)):
    highest = j
    for i in range(j + 1, len(result)):
      if result[i] > result[highest]:
        highest = i
    result[j], result[highest] = result[highest], result[j]
  return result

def insert_position(items, n):
  left = 0
  right = len(items)
  while left < right:
    mid = (left + right) // 2
    if items[mid] < n:
      left = mid + 1
    else:
      right = mid
  return left

print(sort_down([3, 9, 4]))
