def softmax(scores):
    largest = max(scores)
    exponentials = [math.exp(score - largest) for score in scores]
    total = sum(exponentials)
    return [value / total for value in exponentials]


def rounded(values):
    return [round(value, 3) for value in values]


print("점수 2, 1, 0:", rounded(softmax([2.0, 1.0, 0.0])))
print("모두 1000을 더해도:", rounded(softmax([1002.0, 1001.0, 1000.0])))
print("점수를 두 배로:", rounded(softmax([4.0, 2.0, 0.0])))
print("둘 중 하나 고르기:", rounded(softmax([2.0, 0.0])), "sigmoid(2) =", round(sigmoid(2), 3))
