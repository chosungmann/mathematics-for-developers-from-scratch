def multi_head_attention(tokens, weights, heads, mask=None):
    queries, keys, values = (tokens @ weights[name].T for name in ("query", "key", "value"))
    pieces = []
    for columns in np.split(np.arange(tokens.shape[1]), heads):  # 칸을 헤드 수만큼 나눈다
        pieces.append(attention(queries[:, columns], keys[:, columns], values[:, columns], mask))
    return np.concatenate(pieces, axis=1) @ weights["output"].T  # 이어 붙이고 한 번 더 섞는다


def block(tokens, weights, heads, mask=None):
    """트랜스포머 블록 하나. 들어온 모양 그대로 나간다."""
    attended = multi_head_attention(tokens, weights, heads, mask)
    tokens = layer_norm(tokens + attended)  # 잔차 연결, 층 정규화
    hidden = np.maximum(0, tokens @ weights["expand"].T)  # 네 배로 넓히고 ReLU
    return layer_norm(tokens + hidden @ weights["shrink"].T)  # 다시 줄이고, 잔차 연결, 층 정규화


def random_weights(size, generator):
    shapes = {"query": (size, size), "key": (size, size), "value": (size, size), "output": (size, size), "expand": (4 * size, size), "shrink": (size, 4 * size)}
    return {name: generator.normal(size=shape) / np.sqrt(shape[1]) for name, shape in shapes.items()}


block_weights = random_weights(8, generator)
print("들어간 모양:", tokens.shape, "→ 나온 모양:", block(tokens, block_weights, heads=2).shape)
for name, weight in block_weights.items():
    print(f"  {name:7s} {str(weight.shape):8s} {weight.size:4d}개")
print("가중치의 수:", sum(weight.size for weight in block_weights.values()))
