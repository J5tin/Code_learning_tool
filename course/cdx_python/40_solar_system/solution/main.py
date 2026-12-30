from math import pi
from random import choice

planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Saturn']
planet = choice(planets)

if planet == 'Mercury':
  radius = 2440
elif planet == 'Venus':
  radius = 6052
elif planet == 'Earth':
  radius = 6371
elif planet == 'Mars':
  radius = 3390
else:
  radius = 58232

area = 4 * pi * radius * radius
print(f'Area of {planet}: {area}')
