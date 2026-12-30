import pandas as pd

characters = pd.DataFrame({
  "name": ["Thorin", "Elora", "Milo", "Zara", "Pip"],
  "race": ["Dwarf", "Elf", "Halfling", "Human", "Halfling"],
  "class": ["Fighter", "Wizard", "Bard", "Sorcerer", "Rogue"],
  "level": [5, 7, 3, 9, 6],
  "hp": [45, 30, 22, 38, 33],
  "alignment": ["Good", "Neutral", "Good", "Evil", "Neutral"]
})

character_names = characters[["name"]]
print(type(character_names))

basic_stats = characters[["name", "level", "hp"]]
print(basic_stats)

removed_alignment = characters.drop("alignment", axis=1)
print(removed_alignment)
