predictions = np.array([[2.0], [5.0], [4.0]])
targets = np.array([3.0, 5.0, 2.0])

wrong = predictions - targets
print("예측의 모양:", predictions.shape, " 정답의 모양:", targets.shape)
print("그냥 빼면 모양이:", wrong.shape)
print(wrong)

right = predictions.reshape(3) - targets
print("모양을 맞춘 뒤:", right.shape, right)
