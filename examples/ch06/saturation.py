def relu(x):
    return max(0.0, x)


def slope(function, x, step=1e-5):
    return (function(x + step) - function(x - step)) / (2 * step)


for x in [0.5, 2, 6, 10]:
    print(f"x = {x:4}: sigmoid의 기울기 {slope(sigmoid, x):.6f}, ReLU의 기울기 {slope(relu, x):.1f}")
