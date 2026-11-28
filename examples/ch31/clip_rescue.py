print("학습률 2.0, 클리핑 없음     :", train(lambda step: 2.0)[1])
print("학습률 2.0, 한계 0.1로 클리핑:", train(lambda step: 2.0, limit=0.1)[1])

start, end = train(lambda step: 0.02, deviation=0.5)
print(f"29장의 나쁜 초기화(0.5), 클리핑 없음: {start} → {end}")
start, end = train(lambda step: 0.02, deviation=0.5, limit=1.0)
print(f"29장의 나쁜 초기화(0.5), 한계 1.0   : {start} → {end}")
