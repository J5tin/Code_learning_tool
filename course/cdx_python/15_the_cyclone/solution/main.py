height = int(input('What is your height (cm)? '))
credits = int(input('How many credits do you have? '))

tall_enough = height >= 137
enough_credits = credits >= 10

if tall_enough and enough_credits:
  print('Enjoy the ride!')
elif enough_credits:
  print('You are not tall enough to ride.')
elif tall_enough:
  print("You don't have enough credits to ride.")
else:
  print('You are not tall enough, nor do you have enough credits.')
