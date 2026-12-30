from math import sqrt

cat = [2, 1, 1, 1, 1, 0, 0, 0]
dog = [2, 0, 1, 1, 0, 1, 1, 0]
pizza = [0, 0, 0, 0, 0, 0, 0, 3]

def dot(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))

def cosine_similarity(v1, v2):
    lengths = sqrt(dot(v1, v1)) * sqrt(dot(v2, v2))
    if lengths == 0:
        return 0
    return dot(v1, v2) / lengths

print(cosine_similarity(cat, dog))
print(cosine_similarity(cat, pizza))
