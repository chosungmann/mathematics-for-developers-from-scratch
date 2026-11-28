import numpy as np

salaries = np.array([3200, 3400, 3500, 3600, 3800, 4000, 4100])  # 만 원
print("평균  :", round(np.mean(salaries), 1))
print("중앙값:", np.median(salaries))

with_founder = np.append(salaries, 90000)  # 창업자 한 명이 들어왔다
print("창업자를 넣은 평균  :", round(np.mean(with_founder), 1))
print("창업자를 넣은 중앙값:", np.median(with_founder))
