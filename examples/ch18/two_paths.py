def through_two_paths(x):
    a = x + 1
    b = 3 * x
    return a * b


x = 2.0
a, b = x + 1, 3 * x

by_first_path = b * 1
by_second_path = a * 3
print("a를 거치는 길:", by_first_path)
print("b를 거치는 길:", by_second_path)
print("두 길을 더하면:", by_first_path + by_second_path)

h = 1e-6
measured = (through_two_paths(x + h) - through_two_paths(x - h)) / (2 * h)
print("직접 잰 기울기:", round(measured, 4))
