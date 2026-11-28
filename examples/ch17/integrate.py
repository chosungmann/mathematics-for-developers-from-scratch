def integrate(function, start, end, pieces=100_000):
    """막대의 가운데 높이를 써서 넓이를 구한다."""
    width = (end - start) / pieces
    middles = start + (np.arange(pieces) + 0.5) * width
    return np.sum(function(middles)) * width


print("x²을 0부터 1까지   :", round(integrate(square, 0, 1), 6), " (1/3 =", round(1 / 3, 6), ")")
print("sin을 0부터 π까지  :", round(integrate(np.sin, 0, np.pi), 6))
print("sin을 0부터 2π까지 :", round(abs(integrate(np.sin, 0, 2 * np.pi)), 6))
