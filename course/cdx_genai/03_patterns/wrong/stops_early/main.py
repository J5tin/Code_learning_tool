tokens = ["the", "cat", "sat", "on", "the", "mat"]

def get_bigrams(tokens):
    result = []
    for i in range(len(tokens) - 2):
        result.append(tokens[i] + " " + tokens[i + 1])
    return result

print(get_bigrams(tokens))
