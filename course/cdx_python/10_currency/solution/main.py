pesos = int(input('How many pesos do you have? '))
soles = int(input('How many soles do you have? '))
reais = int(input('How many reais do you have? '))

total = pesos * 0.00025 + soles * 0.28 + reais * 0.21
print(total)
