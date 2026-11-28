scores = [2.0, 1.0, 0.0]

exponentials = [math.exp(score) for score in scores]
total = sum(exponentials)
probabilities = [value / total for value in exponentials]

print("exp를 씌우면:", [round(value, 3) for value in exponentials])
print("다 더하면:", round(total, 3))
print("합으로 나누면:", [round(value, 3) for value in probabilities])
print("확률의 합:", sum(probabilities))
