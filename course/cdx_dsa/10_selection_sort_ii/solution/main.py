my_list = [8, 15, 4, 2]

def swap(input_list, index_1, index_2):
  temp = input_list[index_1]
  input_list[index_1] = input_list[index_2]
  input_list[index_2] = temp
  return input_list

for j in range(len(my_list)):
  lowest_index = j
  for i in range(j + 1, len(my_list)):
    if my_list[i] < my_list[lowest_index]:
      lowest_index = i
  my_list = swap(my_list, lowest_index, j)

print(my_list)
