values = [1000.0, 1001.0, 1002.0]

try:
    naive = math.log(sum(math.exp(value) for value in values))
except OverflowError as problem:
    print("그대로 계산하면:", problem)

largest = max(values)
shifted = [value - largest for value in values]
stable = largest + math.log(sum(math.exp(value) for value in shifted))

print("가장 큰 값을 빼고 나면:", shifted)
print("안전하게 계산하면:", stable)
