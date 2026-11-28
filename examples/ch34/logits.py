def softmax(scores):
    shifted = np.exp(scores - np.max(scores))
    return shifted / np.sum(shifted)


logits = np.log(model[number_of["오늘"]])  # 이 모델에서 로짓은 확률의 로그다
print("로짓 중 큰 것 넷:", np.round(np.sort(logits)[::-1][:4], 3))
print("소프트맥스로 되돌리면:", show(softmax(logits)))
print("로짓에 모두 5를 더해도:", show(softmax(logits + 5)))
