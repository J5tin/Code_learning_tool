import random

question = input('Question: ')
number = random.randint(1, 8)

if number == 1:
  answer = 'Yes - definitely'
elif number == 2:
  answer = 'It is decidedly so'
elif number == 3:
  answer = 'Without a doubt'
elif number == 4:
  answer = 'Reply hazy, try again'
elif number == 5:
  answer = 'Ask again later'
elif number == 6:
  answer = 'Better not tell you now'
elif number == 7:
  answer = 'My sources say no'
elif number == 8:
  answer = 'Outlook not so good'
else:
  answer = 'Very doubtful'

print('Magic 8 Ball: ' + answer)
