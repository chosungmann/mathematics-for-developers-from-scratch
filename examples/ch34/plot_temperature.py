import matplotlib.pyplot as plt

temperatures = np.linspace(0.1, 5, 100)
plt.plot(temperatures, [entropy(softmax(logits / temperature)) for temperature in temperatures])
plt.axhline(np.log2(len(tokens)), linestyle="--", color="gray")
plt.xlabel("temperature")
plt.ylabel("entropy (bits)")
plt.grid(True)
plt.show()

print("가장 클 수 있는 엔트로피 log2(16):", round(np.log2(len(tokens)), 3))
print("T = 1의 엔트로피:", round(entropy(softmax(logits)), 3), "/ 2^엔트로피:", round(2 ** entropy(softmax(logits)), 2))
