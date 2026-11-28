import numpy as np

sentences = [
    "나는 오늘 수학을 공부했다", "나는 오늘 책을 읽었다", "나는 어제 수학을 공부했다",
    "나는 어제 영화를 봤다", "나는 오늘 커피를 마셨다", "나는 수학을 좋아한다",
    "너는 오늘 책을 읽었다", "너는 어제 수학을 공부했다", "너는 오늘 커피를 마셨다",
    "너는 영화를 좋아한다", "우리는 오늘 영화를 봤다", "우리는 어제 책을 읽었다",
    "우리는 오늘 수학을 공부했다", "우리는 커피를 좋아한다", "우리는 오늘 수학을 좋아한다",
    "나는 오늘 수학을 좋아한다",
]

words = sorted({word for sentence in sentences for word in sentence.split()})
tokens = ["<시작>", "<끝>"] + words  # 문장의 처음과 끝을 알리는 토큰을 더한다
number_of = {token: number for number, token in enumerate(tokens)}


def encode(sentence):
    return [number_of[token] for token in ["<시작>"] + sentence.split() + ["<끝>"]]


print("토큰의 수:", len(tokens))
print("토큰:", tokens)
print("'나는 오늘 책을 읽었다' →", encode("나는 오늘 책을 읽었다"))
