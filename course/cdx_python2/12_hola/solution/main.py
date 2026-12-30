translations = {
  'spanish': {'hello': 'hola', 'goodbye': 'adiós'},
  'french': {'hello': 'bonjour', 'goodbye': 'au revoir'},
  'italian': {'hello': 'ciao', 'goodbye': 'arrivederci'},
}

def translator(language):
  def translate_word(word):
    return translations[language].get(word.lower(), 'Translation not available')
  return translate_word

to_spanish = translator('spanish')
to_french = translator('french')
print(to_spanish('hello'))
print(to_french('goodbye'))
