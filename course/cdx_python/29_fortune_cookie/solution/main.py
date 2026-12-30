import random

options = [
  'All things are difficult before they are easy.',
  'Someone in your life needs a letter from you.',
  'Do not just think. Act!',
  'Your heart will skip a beat.',
  'The fortune you search for is in another cookie.',
  'Help! I am being held prisoner in a bakery!',
]

def fortune():
  position = random.randint(0, len(options) - 1)
  print(options[position])

fortune()
fortune()
fortune()
