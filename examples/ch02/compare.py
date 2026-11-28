total = 0.0
for _ in range(10):
    total += 0.1

print(total)
print("1.0과 같은가:", total == 1.0)
print("1.0에 충분히 가까운가:", math.isclose(total, 1.0))
print("차이:", abs(total - 1.0))
