total = 0
for i in range(1, 4 + 1):
    total += i**2
    print(f"i = {i}: {i**2} 더함, 지금까지 {total}")

print("합:", total)
print("한 줄로:", sum(i**2 for i in range(1, 4 + 1)))
