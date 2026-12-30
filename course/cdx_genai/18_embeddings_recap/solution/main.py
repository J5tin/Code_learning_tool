from math import sqrt

embeddings = {
    "cat": [0.9, 0.8, 0.1],
    "kitten": [0.8, 0.9, 0.1],
    "dog": [0.9, 0.5, 0.2],
    "car": [0.1, 0.1, 0.9],
    "truck": [0.2, 0.1, 0.8],
    "pizza": [0.1, 0.9, 0.9],
}

def dot(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))

def cosine_similarity(v1, v2):
    return dot(v1, v2) / (sqrt(dot(v1, v1)) * sqrt(dot(v2, v2)))

def most_similar(word):
    others = [other for other in embeddings if other != word]
    return max(others, key=lambda other: cosine_similarity(embeddings[word], embeddings[other]))

print(most_similar("cat"))
print(most_similar("car"))
