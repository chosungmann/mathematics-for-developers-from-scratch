import numpy as np

numbers = np.arange(1, 10)
table = np.outer(numbers, numbers)  # 구구단 표: table[i, j] = (i + 1) × (j + 1)

print(table)
print("칸의 수:", table.size, "/ 표를 만드는 데 쓴 숫자의 수:", 2 * len(numbers))
print("랭크:", np.linalg.matrix_rank(table))
print("셋째 줄은 첫째 줄의 3배인가:", bool(np.all(table[2] == 3 * table[0])))
