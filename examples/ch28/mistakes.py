test_probabilities = forward(test_inputs)[1]
guesses = np.argmax(test_probabilities, axis=1)
wrong = np.flatnonzero(guesses != test_labels)

print(f"시험용 {len(test_labels)}장 중 틀린 것: {len(wrong)}장")
for index in wrong[:5]:
    confidence = test_probabilities[index, guesses[index]]
    print(f"정답 {test_labels[index]} → 모델의 답 {guesses[index]} (확신 {confidence:.2f})")

sure = np.max(test_probabilities, axis=1)
print("맞힌 것의 평균 확신:", round(np.mean(sure[guesses == test_labels]), 3))
print("틀린 것의 평균 확신:", round(np.mean(sure[wrong]), 3))
