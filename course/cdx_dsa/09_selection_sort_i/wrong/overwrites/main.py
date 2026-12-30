my_list = [8, 15, 4, 2]

def swap(input_list, index_1, index_2):
  temp = input_list[index_1]
  input_list[index_1] = input_list[index_2]
  input_list[index_2] = input_list[index_1]
  return input_list

lowest_index = 0
for i in range(len(my_list)):
  if my_list[i] < my_list[lowest_index]:
    lowest_index = i

my_list = swap(my_list, lowest_index, 0)
print(my_list)
