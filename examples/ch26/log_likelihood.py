import math

many_heads, many_tails = 7000, 3000

product = 0.7**many_heads * 0.3**many_tails
print("만 번의 가능도를 그대로 곱하면:", product)


def log_likelihood(chance, heads_count, tails_count):
    return heads_count * np.log(chance) + tails_count * np.log(1 - chance)


print("로그 가능도:", round(log_likelihood(0.7, many_heads, many_tails), 2))

candidates = np.linspace(0.01, 0.99, 99)
candidate_scores = log_likelihood(candidates, many_heads, many_tails)
print("로그 가능도가 가장 큰 p:", round(candidates[np.argmax(candidate_scores)], 2))
print("p = 0.7에서 기울기 7000/p - 3000/(1 - p):", round(7000 / 0.7 - 3000 / 0.3, 6) + 0)
