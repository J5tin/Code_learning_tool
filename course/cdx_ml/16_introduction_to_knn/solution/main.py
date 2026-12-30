import math

fruit = [((150, 8), "apple"), ((160, 7), "apple"), ((155, 9), "apple"),
         ((60, 3), "lemon"), ((65, 2), "lemon"), ((58, 4), "lemon")]
new = (70, 5)

def knn(examples, new, k):
    nearest = sorted(examples, key=lambda example: math.dist(example[0], new))[:k]
    labels = [label for point, label in nearest]
    return max(set(labels), key=labels.count)

print(knn(fruit, new, 3))
