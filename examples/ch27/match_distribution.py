target = np.array([0.5, 0.25, 0.125, 0.125])
logits = np.zeros(4)

for step in range(201):
    belief = softmax(logits)
    if step in (0, 10, 50, 200):
        gap = round(divergence(target, belief, np.log), 5) + 0
        print(f"{step:3d}걸음: {np.round(belief, 3)}  KL 발산 {gap:.5f}")
    logits -= 0.5 * (belief - target)  # 교차 엔트로피의 그래디언트는 belief - target
