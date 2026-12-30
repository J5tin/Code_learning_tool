import csv

best = None
with open('books.csv') as file:
  reader = csv.reader(file)
  next(reader)
  for row in reader:
    if best is None or float(row[3]) > float(best[3]):
      best = row

with open('best.csv', 'w', newline='') as file:
  writer = csv.writer(file)
  writer.writerow(['title', 'author', 'sales'])
  writer.writerow([best[0], best[1], best[3]])

print(best[0])
