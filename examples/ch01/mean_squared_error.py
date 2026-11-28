targets = [3, 5, 2, 6]
predictions = [2, 5, 4, 5]

n = len(targets)
total = 0
for i in range(n):
    difference = targets[i] - predictions[i]
    total += difference**2
    print(f"{targets[i]} - {predictions[i]} = {difference:2d}, 제곱하면 {difference**2}")

loss = total / n
print("제곱의 합:", total)
print("평균 제곱 오차:", loss)
