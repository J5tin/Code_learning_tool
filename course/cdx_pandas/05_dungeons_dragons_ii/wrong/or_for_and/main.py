import pandas as pd

characters = pd.DataFrame({
  "name": ["Thorin", "Elora", "Milo", "Zara", "Pip", "Bram", "Vex"],
  "race": ["Dwarf", "Elf", "Halfling", "Human", "Halfling", "Human", "Elf"],
  "class": ["Fighter", "Wizard", "Bard", "Sorcerer", "Rogue", "Bard", "Warlock"],
  "level": [5, 7, 3, 9, 6, 8, 2]
})

high_level = characters[characters["level"] > 5]
print(high_level)

halfling_bards = characters[(characters["race"] == "Halfling") | (characters["class"] == "Bard")]
print(halfling_bards)

magic_users = characters[(characters["class"] == "Wizard") | (characters["class"] == "Sorcerer")
                         | (characters["class"] == "Warlock")]
print(magic_users)
