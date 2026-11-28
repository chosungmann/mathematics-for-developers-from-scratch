for value in [0.1, 1 / 3, 1000.123, 12345.678]:
    half = float(np.float16(value))
    single = float(np.float32(value))
    print(f"{value:12.6f} → float32 {single:12.6f}, float16 {half:12.6f} (상대 오차 {abs(half - value) / value:.5f})")

print("float16의 간격 (1 근처):", np.finfo(np.float16).eps, "/ float32:", np.finfo(np.float32).eps)
print("float16이 담을 수 있는 가장 큰 수:", float(np.finfo(np.float16).max))
