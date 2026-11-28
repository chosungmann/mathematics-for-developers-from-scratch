import matplotlib.pyplot as plt

priors = np.linspace(0, 1, 201)
plt.plot(priors, posterior(priors, sensitivity, false_positive_rate), label="after a positive test")
plt.plot(priors, priors, linestyle="--", label="before the test")
plt.scatter([prevalence], [once], color="black", zorder=3)
plt.xlabel("prior")
plt.ylabel("posterior")
plt.legend()
plt.grid(True)
plt.show()

for prior in [0.001, 0.01, 0.1, 0.5]:
    after = posterior(prior, sensitivity, false_positive_rate)
    print(f"검사 전 {prior:5.3f} -> 양성 뒤 {after:.4f}")
