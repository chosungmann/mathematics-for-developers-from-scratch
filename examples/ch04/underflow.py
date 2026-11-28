probabilities = [0.1] * 400

product = 1.0
log_sum = 0.0
for probability in probabilities:
    product *= probability
    log_sum += math.log(probability)

print("곱:", product)
print("로그의 합:", log_sum)
