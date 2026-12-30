import random

prefixes = ['Mystic', 'Golden', 'Dark', 'Shadow', 'Silver']
suffixes = ['storm', 'song', 'fire', 'blade', 'whisper']

capped = list(map(lambda word: word.capitalize(), suffixes))
names = [random.choice(prefixes) + ' ' + random.choice(capped) for i in range(10)]
fire_names = list(filter(lambda name: 'Fire' in name, names))

print(names)
print(fire_names)
