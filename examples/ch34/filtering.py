def keep_top_k(distribution, k):
    """확률이 큰 k개만 남기고 다시 합이 1이 되게 나눈다."""
    kept = np.zeros_like(distribution)
    best = ranked(distribution)[:k]
    kept[best] = distribution[best]
    return kept / kept.sum()


def keep_top_p(distribution, p):
    """확률이 큰 것부터 더해서 p를 넘을 때까지만 남긴다."""
    order = ranked(distribution)
    reached = np.cumsum(distribution[order])
    count = int(np.searchsorted(reached, p)) + 1  # p에 닿는 데 필요한 개수
    return keep_top_k(distribution, count)


after_today = model[number_of["오늘"]]
print("원래       :", show(after_today, 6))
print("top-k (3)  :", show(keep_top_k(after_today, 3), 6))
print("top-p (0.9):", show(keep_top_p(after_today, 0.9), 6))
print("top-p로 남은 토큰의 수:", int(np.sum(keep_top_p(after_today, 0.9) > 0)), "/", len(tokens))
