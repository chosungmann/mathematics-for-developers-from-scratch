import numpy as np

examples = {
    "숫자 하나": np.array(7.0),
    "벡터": np.array([1.0, 2.0, 3.0]),
    "행렬": np.zeros((2, 3)),
    "흑백 그림 한 장": np.zeros((28, 28)),
    "컬러 그림 한 장": np.zeros((3, 32, 32)),
    "컬러 그림 16장": np.zeros((16, 3, 32, 32)),
    "단어 5개인 문장 8개": np.zeros((8, 5, 64)),
}

for name, tensor in examples.items():
    print(f"{name}: 모양 {tensor.shape}, 축의 수 {tensor.ndim}, 원소의 수 {tensor.size:,}")
