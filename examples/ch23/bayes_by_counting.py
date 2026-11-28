people = 10_000
prevalence = 0.01  # 병이 있는 사람의 비율
sensitivity = 0.99  # 병이 있을 때 양성이 나올 확률
false_positive_rate = 0.05  # 병이 없는데 양성이 나올 확률

sick = round(people * prevalence)
healthy = people - sick
sick_positive = round(sick * sensitivity)
healthy_positive = round(healthy * false_positive_rate)

print("병이 있는 사람:", sick, "/ 그중 양성:", sick_positive)
print("병이 없는 사람:", healthy, "/ 그중 양성:", healthy_positive)
print("양성인 사람 모두:", sick_positive + healthy_positive)
print("양성 중에 정말 병이 있는 비율:", round(sick_positive / (sick_positive + healthy_positive), 4))
