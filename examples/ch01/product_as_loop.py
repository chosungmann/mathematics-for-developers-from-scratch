import math

product = 1
for i in range(1, 4 + 1):
    product *= i
    print(f"i = {i}: {i} 곱함, 지금까지 {product}")

print("곱:", product)
print("한 줄로:", math.prod(range(1, 4 + 1)))
