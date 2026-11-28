import matplotlib.pyplot as plt
import numpy as np


def descend(rate_at, steps=600):
    """그릇 모양의 손실 0.5 × (x² + y²)을, 잡음 섞인 그래디언트로 내려간다."""
    generator = np.random.default_rng(31)
    position = np.array([8.0, -6.0])
    losses = []
    for step in range(steps):
        gradient = position + generator.normal(size=2)  # 진짜 기울기 + 잡음
        position = position - rate_at(step) * gradient
        losses.append(0.5 * np.sum(position**2))
    return np.array(losses)


runs = {
    "large (0.3)": descend(lambda step: 0.3),
    "small (0.01)": descend(lambda step: 0.01),
    "large to small": descend(lambda step: 0.3 * 0.99**step),
}
for name, losses in runs.items():
    plt.plot(losses, label=name)
    print(f"{name:15s} 20걸음 뒤 {losses[19]:8.4f}, 마지막 100걸음의 평균 {np.mean(losses[-100:]):.4f}")

plt.yscale("log")
plt.xlabel("step")
plt.ylabel("loss")
plt.legend()
plt.grid(True)
plt.show()
