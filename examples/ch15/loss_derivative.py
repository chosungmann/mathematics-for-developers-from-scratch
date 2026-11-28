target = 5.0


def squared_error(prediction):
    return (prediction - target) ** 2


for prediction in [2.0, 5.0, 7.0]:
    formula = 2 * (prediction - target)
    print(
        f"예측 {prediction}: 오차 {squared_error(prediction):4.1f}, "
        f"잰 기울기 {slope_at(squared_error, prediction):5.2f}, 공식 2(예측 - 정답) = {formula:5.2f}"
    )
