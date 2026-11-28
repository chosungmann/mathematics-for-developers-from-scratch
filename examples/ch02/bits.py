value = np.float16(5.5)
bits = format(value.view(np.uint16), "016b")

sign, exponent, fraction = bits[0], bits[1:6], bits[6:]
print("비트:", sign, exponent, fraction)
print("지수:", int(exponent, 2), "- 15 =", int(exponent, 2) - 15)
print("가수: 1 +", int(fraction, 2), "/ 1024 =", 1 + int(fraction, 2) / 1024)
print("값:", (1 + int(fraction, 2) / 1024) * 2 ** (int(exponent, 2) - 15))
