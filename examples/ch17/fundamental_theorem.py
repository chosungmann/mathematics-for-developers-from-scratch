def area_up_to(x):
    return integrate(square, 0, x)


for x in [1.0, 1.5, 2.0]:
    print(f"0부터 {x}까지의 넓이 {area_up_to(x):.4f},  x³/3 = {x**3 / 3:.4f}")

x, h = 1.5, 1e-4
slope_of_area = (area_up_to(x + h) - area_up_to(x - h)) / (2 * h)
print("넓이 함수의 기울기 (x = 1.5):", round(slope_of_area, 4))
print("원래 함수의 높이 (x = 1.5)  :", square(x))
