tokens = ["the", "cat", "sat", "and", "the", "cat", "ran", "and", "the", "cat", "sat"]

def count_next_tokens(tokens):
    counts = {}
    for i in range(len(tokens) - 2):
        bigram = tokens[i] + " " + tokens[i + 1]
        next_token = tokens[i + 2]
        if bigram not in counts:
            counts[bigram] = {}
        counts[bigram][next_token] = counts[bigram].get(next_token, 0) + 1
    return counts

print(count_next_tokens(tokens))
