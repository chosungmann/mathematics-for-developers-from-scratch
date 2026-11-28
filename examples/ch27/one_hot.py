answer = np.array([1.0, 0.0, 0.0])  # 정답은 첫째 클래스
prediction = np.array([0.7, 0.2, 0.1])  # 모델의 출력

print("정답 분포의 엔트로피:", entropy(answer, np.log))
print("교차 엔트로피       :", round(cross_entropy(answer, prediction, np.log), 4))
print("KL 발산             :", round(divergence(answer, prediction, np.log), 4))
print("-log(0.7)           :", round(-math.log(0.7), 4))
