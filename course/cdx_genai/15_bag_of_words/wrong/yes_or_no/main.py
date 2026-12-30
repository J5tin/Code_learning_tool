documents = [
    "the cat sat on the mat",
    "the dog sat on the rug",
    "I love pizza",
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
    return [int(word in words) for word in vocab]

vocab = build_vocab(documents)
print(vocab)
for doc in documents:
    print(bag_of_words(doc, vocab))
