import math


def information(chance):
    """확률이 chance인 일이 일어났을 때의 정보량. 단위는 비트."""
    return -math.log2(chance)


for chance in [1, 1 / 2, 1 / 4, 1 / 8, 1 / 1024]:
    print(f"확률 {chance:8.6f}: 정보량 {information(chance) + 0:5.2f} 비트")

print("독립인 두 일이 함께:", information(1 / 2 * 1 / 4), "=", information(1 / 2), "+", information(1 / 4))
