import pandas as pd
from sklearn.cluster import KMeans

df = pd.DataFrame({
  "city": ["Seattle", "Boston", "Chicago", "Denver", "Miami", "Houston", "Phoenix", "Las Vegas"],
  "temperature": [60, 63, 65, 58, 85, 88, 90, 95],
  "humidity": [80, 75, 78, 72, 85, 90, 20, 15]
})

X = df[["temperature", "humidity"]]
model = KMeans(n_clusters=3, random_state=42)
df["cluster"] = model.fit_predict(X)

print(df)
