def clip(gradient, limit):
    """길이가 limit보다 길면, 방향은 그대로 두고 길이만 limit으로 줄인다."""
    length = np.sqrt(np.sum(gradient**2))
    if length <= limit:
        return gradient
    return gradient * (limit / length)


steep = np.array([3.0, 4.0])
print("원래 그래디언트:", steep, "/ 길이:", np.sqrt(np.sum(steep**2)))
print("길이 1로 자르면:", clip(steep, 1.0), "/ 길이:", round(np.sqrt(np.sum(clip(steep, 1.0) ** 2)), 6))
print("이미 짧으면 그대로:", clip(np.array([0.3, 0.4]), 1.0))
print("칸마다 따로 자르면:", np.clip(steep, -1.0, 1.0), "→ 방향이 달라진다")
