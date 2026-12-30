import pandas as pd
import sklearn.datasets
from sklearn.neighbors import KNeighborsClassifier

data = sklearn.datasets.load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df["target"] = data.target

X = df.drop(columns="target").iloc[:500]
y = df["target"].iloc[:500]
new_tumor = df.drop(columns="target").iloc[[500]]

model = KNeighborsClassifier()
model.fit(X[:50], y[:50])

prediction = model.predict(new_tumor)
print(prediction)
