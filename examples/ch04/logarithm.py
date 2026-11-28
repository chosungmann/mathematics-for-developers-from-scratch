print("2를 몇 번 곱하면 8인가:", math.log2(8))
print("10을 몇 번 곱하면 1000인가:", math.log10(1000))
print("e를 몇 번 곱하면 e인가:", math.log(math.e))

print("백만 개에서 이진 탐색:", math.log2(1_000_000), "번")

# 로그와 지수는 서로를 되돌린다.
print("2 ** log2(10) =", 2 ** math.log2(10))
print("log2(2 ** 10) =", math.log2(2**10))
