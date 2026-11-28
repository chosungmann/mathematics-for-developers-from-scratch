def bell(x):
    return np.exp(-(x**2) / 2) / np.sqrt(2 * np.pi)


print("전체 넓이       :", round(integrate(bell, -8, 8), 4))
print("-1부터 1까지    :", round(integrate(bell, -1, 1), 4))
print("-2부터 2까지    :", round(integrate(bell, -2, 2), 4))
print("0부터 오른쪽 끝 :", round(integrate(bell, 0, 8), 4))
