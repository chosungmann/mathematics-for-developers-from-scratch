import matplotlib.pyplot as plt

strengths = 10.0 ** np.linspace(-6, 1, 50)
train_errors = [error(fit(9, strength), train_x, train_y) for strength in strengths]
test_errors = [error(fit(9, strength), test_x, test_y) for strength in strengths]

plt.plot(strengths, train_errors, label="training error")
plt.plot(strengths, test_errors, label="test error")
plt.xscale("log")
plt.ylim(0, 0.5)
plt.xlabel("strength of regularization")
plt.legend()
plt.grid(True)
plt.show()

best = int(np.argmin(test_errors))
print(f"시험 오차가 가장 작은 λ: {strengths[best]:.4f} (시험 오차 {test_errors[best]:.4f})")
