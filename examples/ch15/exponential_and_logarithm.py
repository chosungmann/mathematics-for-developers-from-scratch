for x in [0.0, 1.0, 2.0]:
    print(f"x = {x}: exp의 값 {math.exp(x):.4f}, exp의 기울기 {slope_at(math.exp, x):.4f}")

for x in [0.5, 1.0, 4.0]:
    print(f"x = {x}: log의 기울기 {slope_at(math.log, x):.4f}, 1/x = {1 / x:.4f}")

print("2의 x제곱의 기울기 (x = 3):", round(slope_at(lambda value: 2**value, 3.0), 4))
print("2의 3제곱 × log(2)        :", round(2**3 * math.log(2), 4))
