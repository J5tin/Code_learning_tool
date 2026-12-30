import numpy as np
from sklearn.impute import SimpleImputer

# age and income
X = np.array([[20, 100], [30, np.nan], [np.nan, 120], [40, 110], [25, 9000]])

median = SimpleImputer(strategy="median")
filled = SimpleImputer().fit_transform(X)
print(filled)

mean = SimpleImputer(strategy="mean")
mean.fit_transform(X)
print(median.statistics_)
print(mean.statistics_)
