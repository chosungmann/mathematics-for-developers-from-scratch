total_steps = 100
start = 0.1

for step in [0, 25, 50, 75, 100]:
    progress = step / total_steps
    learning_rate = start * 0.5 * (1 + math.cos(math.pi * progress))
    print(f"{step:3d}번째 걸음: 학습률 {learning_rate:.4f}")
