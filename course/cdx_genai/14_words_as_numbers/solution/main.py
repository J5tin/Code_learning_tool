vocab = ["cat", "dog", "Tuesday", "happy", "sad"]

def one_hot(word, vocab):
    vector = [0] * len(vocab)
    vector[vocab.index(word)] = 1
    return vector

def hamming(v1, v2):
    return sum(1 for a, b in zip(v1, v2) if a != b)

cat = one_hot("cat", vocab)
dog = one_hot("dog", vocab)
print(dog)
print(hamming(cat, dog))
print(hamming(cat, one_hot("Tuesday", vocab)))
