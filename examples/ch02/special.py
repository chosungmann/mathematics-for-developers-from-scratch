import math

huge = 1e308
infinity = huge * 10
print("너무 큰 수:", infinity)

not_a_number = infinity - infinity
print("무한대 - 무한대:", not_a_number)
print("nan + 1:", not_a_number + 1)
print("nan == nan:", not_a_number == not_a_number)
print("nan인지 확인:", math.isnan(not_a_number))
