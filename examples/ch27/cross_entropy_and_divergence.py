def cross_entropy(truth, belief, log=np.log2):
    """진짜 분포가 truth인데 belief라고 믿을 때의 평균 정보량."""
    used = truth > 0
    return -np.sum(truth[used] * log(belief[used])) + 0


def divergence(truth, belief, log=np.log2):
    """KL 발산: 잘못 믿어서 더 드는 양."""
    return cross_entropy(truth, belief, log) - entropy(truth, log)


uniform = np.full(4, 1 / 4)
skewed = np.array([0.7, 0.1, 0.1, 0.1])

for name, belief in [("진짜와 같게", letters), ("고르게", uniform), ("A에 치우치게", skewed)]:
    wasted = round(divergence(letters, belief), 4) + 0
    print(f"교차 엔트로피 {cross_entropy(letters, belief):.4f}, KL 발산 {wasted:.4f}  ({name} 믿을 때)")

print("순서를 바꾸면 다르다:", round(divergence(letters, skewed), 4), "대", round(divergence(skewed, letters), 4))
