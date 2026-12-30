import re

def tokenize(text):
    return re.findall(r"\w+", text)

print(tokenize("Hello, world."))
