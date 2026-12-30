from sklearn.datasets import load_wine
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.neighbors import KNeighborsClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

settings = {"n_neighbors": [1, 3, 5, 7, 9], "weights": ["uniform", "distance"]}
search = GridSearchCV(KNeighborsClassifier(), settings, cv=5)
search.fit(X_train, y_train)

print(search.best_params_)
print(search.score(X_test, y_test))
