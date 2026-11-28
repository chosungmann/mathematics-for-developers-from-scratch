import matplotlib.pyplot as plt

steps = np.arange(500)
for schedule, name in [(constant, "constant"), (step_decay, "step"), (cosine, "cosine"), (warmup_cosine, "warmup + cosine")]:
    plt.plot(steps, [schedule(step, 500, 0.1) for step in steps], label=name)

plt.xlabel("step")
plt.ylabel("learning rate")
plt.legend()
plt.grid(True)
plt.show()

total = sum(cosine(step, 500, 0.1) for step in steps)
print("코사인 스케줄의 평균 학습률:", round(total / 500, 4))
