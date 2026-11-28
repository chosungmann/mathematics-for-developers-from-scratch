def batch_norm(values, tiny=1e-5):
    """열마다(배치를 따라) 평균을 빼고 표준편차로 나눈다."""
    center = values.mean(axis=0)
    return (values - center) / np.sqrt(values.var(axis=0) + tiny)


def layer_norm(values, tiny=1e-5):
    """줄마다(샘플 하나 안에서) 평균을 빼고 표준편차로 나눈다."""
    center = values.mean(axis=1, keepdims=True)
    return (values - center) / np.sqrt(values.var(axis=1, keepdims=True) + tiny)


table = np.array([[1.0, 2.0, 3.0], [4.0, 6.0, 8.0], [7.0, 4.0, 13.0], [0.0, 0.0, 12.0]])
print("배치 정규화: 열의 평균", np.round(batch_norm(table).mean(axis=0), 6) + 0, "열의 표준편차", np.round(batch_norm(table).std(axis=0), 3))
print("층 정규화  : 줄의 평균", np.round(layer_norm(table).mean(axis=1), 6) + 0, "줄의 표준편차", np.round(layer_norm(table).std(axis=1), 3))
print("층 정규화한 첫 줄:", np.round(layer_norm(table)[0], 3))
print("층 정규화한 둘째 줄:", np.round(layer_norm(table)[1], 3))
