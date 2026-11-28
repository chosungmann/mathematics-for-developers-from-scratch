generator = np.random.default_rng(0)
samples = generator.normal(size=100_000)  # 가중치라고 치자

for bits in [8, 6, 4, 2]:
    scale = np.max(np.abs(samples)) / (2 ** (bits - 1) - 1)
    errors = dequantize(quantize(samples, scale, bits=bits), scale) - samples
    measured = np.sqrt(np.mean(errors**2))
    print(f"{bits}비트: 칸 {2**bits:3d}개, 눈금 간격 {scale:.4f}, 오차의 크기 {measured:.4f} (간격 / √12 = {scale / np.sqrt(12):.4f})")
