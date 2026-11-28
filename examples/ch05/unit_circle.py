for degrees in [0, 45, 60, 90, 180, 270]:
    angle = math.radians(degrees)
    x = math.cos(angle)
    y = math.sin(angle)
    print(f"{degrees:3d}도: 가로 cos = {x:6.3f}, 세로 sin = {y:6.3f}, 원점에서의 거리 = {math.hypot(x, y):.3f}")
