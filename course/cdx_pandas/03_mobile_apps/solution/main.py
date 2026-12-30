import pandas as pd

apps = pd.DataFrame({
  "app_name": ["Chatty", "Snapper", "MapIt", "Tunes", "Notes", "Runner"],
  "downloads": [500, 300, 450, 800, 120, 230],
  "rating": [4.1, None, 4.6, 4.8, 3.9, None]
})

print(apps.head(3))
apps.info()
print(apps.describe())

average_downloads = 400
missing_ratings = 2
