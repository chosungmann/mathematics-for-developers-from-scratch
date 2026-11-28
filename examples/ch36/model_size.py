import numpy as np

parameters = 7_000_000_000  # 매개변수가 70억 개인 모델

for name, bits in [("float32", 32), ("float16", 16), ("int8", 8), ("4비트", 4)]:
    gigabytes = parameters * bits / 8 / 1e9
    print(f"{name:8s}: 숫자 하나에 {bits:2d}비트 → {gigabytes:5.1f} GB")

print("NumPy가 말하는 바이트 수:", np.dtype(np.float32).itemsize, np.dtype(np.float16).itemsize, np.dtype(np.int8).itemsize)
