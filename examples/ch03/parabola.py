def error(w):
    return (2 + w) ** 2


def expanded(w):
    return w**2 + 4 * w + 4


for w in [-4, -3, -2, -1, 0]:
    print(f"w = {w}: {error(w)}  펼친 식: {expanded(w)}")
