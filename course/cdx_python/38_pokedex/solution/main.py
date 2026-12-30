class Pokemon:
  def __init__(self, entry, name, types, description, is_caught):
    self.entry = entry
    self.name = name
    self.types = types
    self.description = description
    self.is_caught = is_caught

  def speak(self):
    print(f'{self.name}, {self.name}!')

  def display_details(self):
    print(f'Entry Number: {self.entry}')
    print(f'Name: {self.name}')
    print('Type: ' + '/'.join(self.types))
    print(f'Description: {self.description}')
    if self.is_caught:
      print(f'{self.name} has already been caught!')
    else:
      print(f"{self.name} hasn't been caught yet.")

pikachu = Pokemon(25, 'Pikachu', ['Electric'], 'Its cheeks store electricity.', True)
charizard = Pokemon(6, 'Charizard', ['Fire', 'Flying'], 'It spits fire.', False)
gyarados = Pokemon(130, 'Gyarados', ['Water', 'Flying'], 'It has a bad temper.', False)

pikachu.speak()
charizard.speak()
gyarados.speak()
charizard.display_details()
