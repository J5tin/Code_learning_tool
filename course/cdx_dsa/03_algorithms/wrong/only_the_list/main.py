def insertion_sort(arr):
  for i in range(1, len(arr) - 1):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
      arr[j + 1] = arr[j]
      j -= 1
    arr[j + 1] = key
  return arr

# Change this list
input_list = [5, 3, 8, 4, 2, 10, 1]
print(insertion_sort(input_list))
