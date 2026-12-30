"""A stand-in for the real wikipedia module. It knows only a few titles."""

TITLES = ['Philosophy of life', 'Meaning of life', 'Life', '42 (number)', 'Python (language)']


def search(text):
  words = text.lower().split()
  return [title for title in TITLES if any(word in title.lower() for word in words)]
