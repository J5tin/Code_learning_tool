from sklearn.datasets import load_wine
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

scores = {}
for k in range(1, 16):
    model = KNeighborsClassifier(n_neighbors=k)
    scores[k] = cross_val_score(model, X_train, y_train, cv=5).mean()

best_k = max(scores, key=scores.get)
final = KNeighborsClassifier(n_neighbors=best_k).fit(X_train, y_train)
print(best_k, final.score(X_test, y_test))
