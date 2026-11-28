a, b = 2.0, 3.0

# 앞으로: 값을 계산하며 적어 둔다.
d = a * b
e = d + a
L = e**2
print(f"앞으로: d = {d}, e = {e}, L = {L}")

# 뒤로: 끝에서부터 그래디언트를 곱해 온다.
gradient_L = 1.0
gradient_e = gradient_L * 2 * e      # L = e² 이니 2e
gradient_d = gradient_e * 1          # e = d + a 이니 1
gradient_a = gradient_e * 1          # e = d + a 에서 a로 가는 길
gradient_b = gradient_d * a          # d = a × b 이니 상대방 a
gradient_a += gradient_d * b         # d = a × b 에서 a로 가는 또 하나의 길
print(f"뒤로: dL/de = {gradient_e}, dL/dd = {gradient_d}, dL/da = {gradient_a}, dL/db = {gradient_b}")
