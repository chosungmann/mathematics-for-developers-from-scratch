def cosine_similarity(first, second):
    return (first @ second) / (np.linalg.norm(first) * np.linalg.norm(second))


pairs = {
    "(3, 4)와 (4, 3)": (np.array([3, 4]), np.array([4, 3])),
    "같은 방향, 길이만 다름": (np.array([1, 2]), np.array([10, 20])),
    "직각": (np.array([1, 0]), np.array([0, 5])),
    "정반대": (np.array([1, 2]), np.array([-1, -2])),
}

for name, (first, second) in pairs.items():
    print(f"{name}: {cosine_similarity(first, second):.2f}")
