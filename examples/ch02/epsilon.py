probability = 0.0

try:
    print(math.log(probability))
except ValueError as problem:
    print("log(0)은 계산할 수 없다:", problem)

epsilon = 1e-7
print("아주 작은 수를 더하면:", math.log(probability + epsilon))
