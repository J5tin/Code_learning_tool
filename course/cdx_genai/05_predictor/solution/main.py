text = "the cat sat on the mat and the cat sat on the sofa and the cat sat on the mat ."

tokens = text.split()
counts = {}
for i in range(len(tokens) - 2):
    bigram = tokens[i] + " " + tokens[i + 1]
    following = counts.setdefault(bigram, {})
    following[tokens[i + 2]] = following.get(tokens[i + 2], 0) + 1

def predict_next(phrase):
    tokens = phrase.lower().split()
    if len(tokens) < 2:
        return None
    options = counts.get(tokens[-2] + " " + tokens[-1])
    if options is None:
        return None
    return max(options, key=options.get)

def generate(phrase, length):
    for _ in range(length):
        token = predict_next(phrase)
        if token is None:
            break
        phrase += " " + token
    return phrase

print(generate("the cat", 5))
