import pandas as pd

apps = pd.DataFrame({
  "app_name": ["Chatty", "Snapper", "MapIt", "Tunes", "Notes"],
  "rating": [4.1, 3.5, 4.6, 4.8, 3.9]
})

apps["downloaded"] = [True, False, True, True, False]
apps = apps.sort_values("rating", ascending=False)
apps = apps.rename(columns={"app_name": "name"})

print(apps)
