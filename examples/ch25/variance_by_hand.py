xs = np.array([1.0, 2.0, 3.0, 4.0, 5.0])

center = np.sum(xs) / len(xs)
deviations = xs - center
spread = np.sum(deviations**2) / len(xs)

print("평균          :", center)
print("벗어난 거리   :", deviations)
print("분산          :", spread)
print("표준편차      :", round(np.sqrt(spread), 4))
print("np.var, np.std:", np.var(xs), round(np.std(xs), 4))
