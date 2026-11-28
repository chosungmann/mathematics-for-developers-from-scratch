def generate(generator, temperature=1.0, top_k=None, top_p=None, limit=8):
    """<시작>에서 출발해 <끝>이 나올 때까지 한 토큰씩 뽑아 붙인다."""
    current, written = number_of["<시작>"], []
    for _ in range(limit):
        distribution = softmax(np.log(model[current]) / temperature)
        if top_k is not None:
            distribution = keep_top_k(distribution, top_k)
        if top_p is not None:
            distribution = keep_top_p(distribution, top_p)
        current = generator.choice(len(tokens), p=distribution)
        if tokens[current] == "<끝>":
            break
        written.append(tokens[current])
    return " ".join(written)


generator = np.random.default_rng(0)
print("늘 1등만 (top-k = 1):", generate(generator, top_k=1))
for name, options in [("그대로 뽑기", {}), ("T = 2", {"temperature": 2.0}), ("top-p = 0.9", {"top_p": 0.9})]:
    print(name)
    for _ in range(3):
        print("   ", generate(generator, **options))
