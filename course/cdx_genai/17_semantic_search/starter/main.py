from math import sqrt

documents = [
    "the cat sat on the warm mat",
    "the dog chased a stick in the yard",
    "I love pizza and pasta for dinner",
    "the kitten purred while she slept",
]

def build_vocab(docs):
    vocab = []
    for doc in docs:
        for word in doc.split():
            if word not in vocab:
                vocab.append(word)
    return vocab

def bag_of_words(doc, vocab):
    words = doc.split()
    return [words.count(word) for word in vocab]

def dot(v1, v2):
    return sum(a * b for a, b in zip(v1, v2))

def cosine_similarity(v1, v2):
    lengths = sqrt(dot(v1, v1)) * sqrt(dot(v2, v2))
    return dot(v1, v2) / lengths if lengths else 0

# Write your code here
