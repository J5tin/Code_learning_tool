with open('message.txt', 'w') as file:
  file.write('This is a secret.')

with open('message.txt', 'r') as file:
  original = file.read()
print(original)

with open('message.txt', 'w') as file:
  file.write('This message was unsent.')

with open('message.txt', 'r') as file:
  print(file.read())
