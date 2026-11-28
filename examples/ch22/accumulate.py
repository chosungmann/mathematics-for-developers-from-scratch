w = Value(3.0)

for attempt in range(1, 4):
    loss = w * w
    loss.backward()
    print(f"{attempt}번째 backward 뒤 w의 그래디언트: {w.gradient}")

w.gradient = 0.0
loss = w * w
loss.backward()
print("0으로 지우고 다시 구하면:", w.gradient)
