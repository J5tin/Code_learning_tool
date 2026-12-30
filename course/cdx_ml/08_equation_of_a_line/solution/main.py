hours = [1, 2, 3, 4, 5]
scores = [52, 58, 61, 69, 75]

def fit_line(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    above = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    below = sum((x - mx) ** 2 for x in xs)
    m = above / below
    return m, my - m * mx

m, b = fit_line(hours, scores)
print(m)
print(b)
print(m * 6 + b)
