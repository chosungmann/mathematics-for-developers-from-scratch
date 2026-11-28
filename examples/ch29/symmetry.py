import numpy as np

inputs = np.array([[0.5, -1.0, 2.0]])
first = np.full((4, 3), 0.3)  # 가운데 층 네 칸의 가중치를 모두 같은 값으로
second = np.full((1, 4), 0.3)

hidden = np.maximum(0, inputs @ first.T)
output = hidden @ second.T
gradient_output = output - 1.0  # 정답이 1인 제곱 오차의 그래디언트
gradient_hidden = (gradient_output @ second) * (hidden > 0)
gradient_first = gradient_hidden.T @ inputs

print("가운데 층의 값:", hidden[0])
print("첫째 층 가중치의 그래디언트 (줄마다 한 칸):")
print(gradient_first)
print("네 줄이 모두 같은가:", bool(np.all(gradient_first == gradient_first[0])))
