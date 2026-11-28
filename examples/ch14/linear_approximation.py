slope = 2  # x = 1에서의 기울기

for change in [1, 0.1, 0.01]:
    real = f(1 + change)
    guess = f(1) + slope * change
    print(f"x를 {change:<4}만큼 옮기면: 진짜 값 {real:.4f}, 접선으로 어림한 값 {guess:.4f}, 차이 {real - guess:.4f}")
