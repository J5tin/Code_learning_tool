numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

def binary_search(input_list, target):
  left = 0
  right = len(input_list) - 1
  while left <= right:
    mid = (left + right) // 2
    if input_list[mid] == target:
      return True
    elif target < input_list[mid]:
      right = mid - 1
    else:
      left = mid + 1
  return False

print(binary_search(numbers, 23))
print(binary_search(numbers, 24))
print(binary_search([], 23))
