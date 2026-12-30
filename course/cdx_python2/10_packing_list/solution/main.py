import csv

rows = [['Item', 'Quantity'], ['Mugs', 2], ['Hangers', 30]]

try:
  with open('packing_list.csv') as file:
    for row in csv.reader(file):
      print(row)
except FileNotFoundError:
  print('No packing list found. Making a new one.')
  with open('packing_list.csv', 'w', newline='') as file:
    csv.writer(file).writerows(rows)
