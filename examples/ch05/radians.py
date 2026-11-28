import math

for degrees in [0, 30, 45, 60, 90, 180, 360]:
    radians = degrees * math.pi / 180
    print(f"{degrees:3d}도 = {radians:.4f} 라디안")

# 흔한 실수: 도를 그대로 넣는다.
print("sin(90)을 그대로:", math.sin(90))
print("라디안으로 바꿔서:", math.sin(math.radians(90)))
