def count_words(words):
  counts = {}
  for word in words:
    counts[word] = counts.get(word, 0) + 1
  return counts

def pair_with_sum(items, s):
  seen = set()
  for x in items:
    seen.add(x)
    if s - x in seen:
      return True
  return False

print(count_words(['a', 'b', 'a']))
print(pair_with_sum([1, 5, 9], 14))
