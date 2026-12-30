def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def is_palindrome(text):
    clean = [char for char in text.lower() if char.isalnum()]
    return clean == clean[::-1]

print(average([]))
print(is_palindrome("A man, a plan, a canal: Panama"))
