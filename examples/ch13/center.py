heights_and_weights = np.array([
    [170.0, 60.0],
    [180.0, 80.0],
    [160.0, 50.0],
    [174.0, 66.0],
])

column_means = heights_and_weights.mean(axis=0)
centered = heights_and_weights - column_means

print("열마다 평균:", column_means)
print("평균을 뺀 값:")
print(centered)
print("뺀 뒤의 열 평균:", centered.mean(axis=0))
