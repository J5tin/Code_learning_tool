import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

customers = pd.DataFrame({
  "age": [22, 25, None, 45, 52, 48],
  "income": [200, 250, 220, 800, None, 900],
  "city": ["Oslo", "Oslo", "Bergen", "Bergen", "Oslo", "Bergen"],
  "buys": ["no", "no", "no", "yes", "yes", "yes"]
})
new = pd.DataFrame({"age": [None, 50], "income": [210, 850], "city": ["Oslo", "Tromso"]})

X = customers[["age", "income", "city"]]
y = customers["buys"]

prepare = ColumnTransformer([
    ("numbers", make_pipeline(SimpleImputer(), StandardScaler()), ["age", "income"]),
    ("texts", OneHotEncoder(handle_unknown="ignore"), ["city"]),
])
model = make_pipeline(prepare, KNeighborsClassifier(n_neighbors=3))
model.fit(X, y)

predictions = model.predict(new)
print(predictions)
