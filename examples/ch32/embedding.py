import numpy as np

vocabulary = {"나는": 0, "배를": 1, "사과를": 2, "버스를": 3, "먹었다": 4, "탔다": 5}

# 줄 하나가 토큰 하나의 벡터. 칸의 뜻: [과일, 탈것, 먹기, 타기, 사람]. 손으로 지은 숫자다.
embeddings = np.array([
    [0.0, 0.0, 0.0, 0.0, 1.0],  # 나는
    [1.0, 1.0, 0.0, 0.0, 0.0],  # 배를: 과일일 수도 탈것일 수도 있다
    [1.0, 0.0, 0.0, 0.0, 0.0],  # 사과를
    [0.0, 1.0, 0.0, 0.0, 0.0],  # 버스를
    [0.0, 0.0, 1.0, 0.0, 0.0],  # 먹었다
    [0.0, 0.0, 0.0, 1.0, 0.0],  # 탔다
])


def embed(sentence):
    """문장을 토큰 번호로 바꾸고, 번호마다 임베딩 표의 줄을 꺼낸다."""
    numbers = [vocabulary[token] for token in sentence.split()]
    return embeddings[numbers]


sentence = "나는 배를 먹었다"
print("토큰 번호:", [vocabulary[token] for token in sentence.split()])
print("꺼낸 벡터의 모양:", embed(sentence).shape)
print(embed(sentence))

one_hot = np.zeros(6)
one_hot[1] = 1
print("원-핫 벡터에 표를 곱해도 같은 줄:", one_hot @ embeddings)
