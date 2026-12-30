my_list = [8, 15, 4, 2]

def swap(input_list, index_1, index_2):
  temp = input_list[index_1]
  input_list[index_1] = input_list[index_2]
  input_list[index_2] = temp
  return input_list

# Write your code here
