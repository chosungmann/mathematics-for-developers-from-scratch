sentence = generator.normal(size=(4, 16))  # 토큰 4개의 임베딩
backward = sentence[::-1]  # 같은 토큰을 거꾸로

plain = attention(sentence, sentence, sentence)
plain_backward = attention(backward, backward, backward)
print("위치 없이: 첫 토큰의 출력이 순서를 바꿔도 같은가:", np.allclose(plain[0], plain_backward[-1]))

placed = sentence + positional_encoding(4, 16)  # 임베딩에 위치 인코딩을 더한다
placed_backward = backward + positional_encoding(4, 16)
with_position = attention(placed, placed, placed)
with_position_backward = attention(placed_backward, placed_backward, placed_backward)
print("위치를 더하면: 같은가:", np.allclose(with_position[0], with_position_backward[-1]))
