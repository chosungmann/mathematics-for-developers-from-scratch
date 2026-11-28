best_weight = None
best_error = None

for step in range(-6, 1):
    weight = step / 2
    current_error = error(weight)
    print(f"가중치 {weight:4.1f} -> 오차 {current_error:.2f}")
    if best_error is None or current_error < best_error:
        best_weight = weight
        best_error = current_error

print("오차가 가장 작은 가중치:", best_weight)
