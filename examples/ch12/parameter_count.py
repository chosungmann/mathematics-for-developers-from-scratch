sizes = [(784, 128), (128, 64), (64, 10)]

total = 0
for input_size, output_size in sizes:
    count = input_size * output_size + output_size
    total += count
    print(f"{input_size:3d} -> {output_size:3d}: 가중치 {input_size * output_size:6,d} + 편향 {output_size:3d} = {count:7,d}")

print(f"전체: {total:,d}")
