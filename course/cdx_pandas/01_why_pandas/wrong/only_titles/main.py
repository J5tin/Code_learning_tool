import pandas as pd

movies = pd.DataFrame({
  "title": ["Up", "Ponyo", "Shrek", "Coco"],
  "year": [2009, 2008, 2001, 2017],
  "rating": [8.3, 7.6, 7.9, 8.4]
})

print(movies["title"])
print(movies.shape)
