import numpy as np

for kind in (np.float16, np.float32, np.float64):
    third = kind(1) / kind(3)
    print(f"{kind.__name__}: {third}")

big = np.float32(16_777_216)
print("1을 더해도 그대로인가:", big + np.float32(1) == big)
