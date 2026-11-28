import math

for n in [1, 10, 100, 10_000, 1_000_000]:
    print(f"n = {n:>9,}: {(1 + 1 / n) ** n:.6f}")

print("math.e          :", f"{math.e:.6f}")
