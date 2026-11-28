generator = np.random.default_rng(0)
count = 1_000_000

is_sick = generator.random(count) < prevalence
chance_of_positive = np.where(is_sick, sensitivity, false_positive_rate)
is_positive = generator.random(count) < chance_of_positive

print("양성이 나온 사람:", np.sum(is_positive), "명")
print("그중 정말 병이 있는 비율:", round(np.mean(is_sick[is_positive]), 4))
print("베이즈 정리로 구한 값  :", round(once, 4))
