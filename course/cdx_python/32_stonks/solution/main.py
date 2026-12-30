stock_prices = [34.68, 36.09, 34.94, 33.97, 34.68, 35.82, 43.41, 44.29, 44.65, 53.56,
                49.85, 48.71, 48.71, 49.94, 48.53, 47.03, 46.59, 48.62, 44.21, 47.21]

def price_at(i):
  return stock_prices[i - 1]

def max_price(a, b):
  highest = price_at(a)
  for i in range(a, b + 1):
    highest = max(highest, price_at(i))
  return highest

def min_price(a, b):
  lowest = price_at(a)
  for i in range(a, b + 1):
    lowest = min(lowest, price_at(i))
  return lowest

print(max_price(1, 15))
print(min_price(5, 10))
print(price_at(3))
