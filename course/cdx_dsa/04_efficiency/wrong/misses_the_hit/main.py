def linear_looks(numbers, target):
  looks = 0
  for number in numbers:
    looks += 1
    if number == target:
      break
  return looks

def binary_looks(numbers, target):
  looks = 0
  left = 0
  right = len(numbers) - 1
  while left <= right:
    mid = (left + right) // 2
    if numbers[mid] == target:
      break
    elif numbers[mid] < target:
      left = mid + 1
      looks += 1
    else:
      right = mid - 1
      looks += 1
  return looks

numbers = list(range(1, 100001))
print('Linear:', linear_looks(numbers, 90000))
print('Binary:', binary_looks(numbers, 90000))
