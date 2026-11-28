import math

# (단어, 앞의 단어들이 주어졌을 때 이 단어가 나올 확률). 지어낸 숫자다.
steps = [("나는", 0.2), ("오늘", 0.1), ("수학을", 0.05), ("공부했다", 0.4)]

sentence_probability = 1.0
log_probability = 0.0
for word, conditional_probability in steps:
    sentence_probability *= conditional_probability
    log_probability += math.log(conditional_probability)
    print(f"조건부 확률 {conditional_probability:4.2f}  여기까지의 확률 {sentence_probability:.6f}  {word}")

print("로그를 더한 값:", round(log_probability, 4))
print("되돌린 확률  :", round(math.exp(log_probability), 6))
