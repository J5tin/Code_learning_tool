numbers = [57, 10, 82, 36, 89, 46, 13, 23, 92, 48]

even_numbers = [n for n in numbers if n % 2 == 0]
squares = [n ** 2 for n in numbers if n % 2 == 1]

print(even_numbers)
print(squares)
