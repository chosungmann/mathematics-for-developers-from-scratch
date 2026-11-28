import math


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


x = 0.7
u = 1 + math.exp(-x)

outer_slope = -1 / u**2
inner_slope = -math.exp(-x)
by_chain_rule = outer_slope * inner_slope
by_formula = sigmoid(x) * (1 - sigmoid(x))

print("연쇄 법칙으로:", round(by_chain_rule, 6))
print("공식으로     :", round(by_formula, 6))
print("직접 잰 기울기:", round(slope_at(sigmoid, x), 6))
