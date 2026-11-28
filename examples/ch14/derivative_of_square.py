def slope_at(function, x, h=1e-6):
    return (function(x + h) - function(x - h)) / (2 * h)


for x in [-2, -1, 0, 1, 3]:
    print(f"x = {x:2d}: 잰 기울기 {slope_at(f, x):7.4f}, 식으로 구한 2x = {2 * x}")
