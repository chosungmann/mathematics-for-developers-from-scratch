heads, tails = 7, 3


def likelihood(chance):
    """앞면이 나올 확률이 chance인 동전에서 앞면 7번, 뒷면 3번이 나올 확률."""
    return chance**heads * (1 - chance) ** tails


for chance in [0.3, 0.5, 0.6, 0.7, 0.8, 0.9]:
    print(f"p = {chance}: 가능도 {likelihood(chance):.6f}")
