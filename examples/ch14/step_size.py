true_slope = 2.0

for exponent in [1, 3, 5, 8, 11, 13, 15]:
    h = 10.0**-exponent
    measured = (f(1 + h) - f(1)) / h
    print(f"h = 1e-{exponent:<2}: 잰 기울기 {measured:.10f}, 오차 {abs(measured - true_slope):.1e}")
