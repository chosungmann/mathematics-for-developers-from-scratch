import numpy as np


def entropy(distribution, log=np.log2):
    """정보량의 기댓값. 확률이 0인 칸은 건너뛴다(0 × log 0 은 0으로 친다)."""
    positive = distribution[distribution > 0]
    return -np.sum(positive * log(positive)) + 0


print("공정한 동전      :", entropy(np.array([0.5, 0.5])))
print("찌그러진 동전    :", round(entropy(np.array([0.9, 0.1])), 4))
print("늘 앞면인 동전   :", entropy(np.array([1.0, 0.0])))
print("공정한 주사위    :", round(entropy(np.full(6, 1 / 6)), 4), "/ log2(6) =", round(math.log2(6), 4))

letters = np.array([1 / 2, 1 / 4, 1 / 8, 1 / 8])  # A, B, C, D가 나올 확률
code_lengths = np.array([1, 2, 3, 3])  # 부호 0, 10, 110, 111의 길이
print("글자 분포의 엔트로피:", entropy(letters))
print("부호의 평균 길이    :", np.sum(letters * code_lengths))
