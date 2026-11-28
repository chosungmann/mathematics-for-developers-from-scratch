def f(x):
    return x


start, end = 0.0, 2.0
for pieces in [4, 8, 100, 10_000]:
    width = (end - start) / pieces
    total = 0.0
    for i in range(pieces):
        left_edge = start + i * width
        total += f(left_edge) * width
    print(f"막대 {pieces:6,d}개: 넓이의 합 {total:.4f}")

print("삼각형의 넓이: 밑변 2 × 높이 2 ÷ 2 =", 2 * 2 / 2)
