"""34장: 언어 모델의 확률에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

# 움직이는 그림 ch34_decoding을 브라우저에서 확인할 때 대조할 값: T = 0.5, top-p 0.9에서 큰 확률 넷.
FIGURE_VALUES = [0.666, 0.167, 0.167, 0.0]
EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch34_expected.json").read_text())


def test_corpus_and_counts(run_chapter):
    namespace = run_chapter("ch34")
    tokens, counts, number_of = namespace["tokens"], namespace["counts"], namespace["number_of"]
    assert len(tokens) == 16 and tokens[:2] == ["<시작>", "<끝>"]
    assert namespace["encode"]("나는 오늘 책을 읽었다") == [0, 3, 10, 14, 12, 1]
    # 문장 16개: <시작>에서 나가는 화살표가 16개, <끝>으로 들어오는 화살표가 16개.
    assert counts[number_of["<시작>"]].sum() == 16 and counts[:, number_of["<끝>"]].sum() == 16
    today = counts[number_of["오늘"]]
    assert {tokens[number]: int(count) for number, count in enumerate(today) if count > 0} == {"수학을": 4, "영화를": 1, "책을": 2, "커피를": 2}
    # reference/ch34_language_model.py가 쓰는 토큰 번호와 맞는지.
    assert [number_of[token] for token in ("수학을", "책을", "커피를", "영화를")] == [7, 14, 15, 9]


def test_bigram_model_is_the_maximum_likelihood_estimate(run_chapter):
    namespace = run_chapter("ch34")
    model, number_of = namespace["model"], namespace["number_of"]
    assert model.sum(axis=1) == pytest.approx(np.ones(16))
    today = model[number_of["오늘"]]
    # 본문의 손 계산: (4 + 0.01) / (9 + 16 × 0.01) = 4.01 / 9.16 = 0.438.
    assert today[number_of["수학을"]] == pytest.approx(4.01 / 9.16)
    assert 4.01 / 9.16 == pytest.approx(0.438, abs=5e-4)
    assert 4 / 9 == pytest.approx(0.444, abs=5e-4)
    assert today == pytest.approx(np.array(EXPECTED["softmax"]), abs=1e-12)
    # 한 번도 못 본 쌍에도 0이 아닌 확률이 있다.
    assert model.min() > 0.0005


def test_logits(run_chapter):
    namespace = run_chapter("ch34")
    softmax, logits, model, number_of = namespace["softmax"], namespace["logits"], namespace["model"], namespace["number_of"]
    assert softmax(logits) == pytest.approx(model[number_of["오늘"]])
    # 로짓에 같은 수를 더해도 확률은 그대로다.
    for shift in (-3.0, 5.0, 100.0):
        assert softmax(logits + shift) == pytest.approx(softmax(logits))
    # 본문의 손 계산: log 0.438 = −0.826.
    assert math.log(4.01 / 9.16) == pytest.approx(-0.826, abs=5e-4)


def test_temperature(run_chapter):
    namespace = run_chapter("ch34")
    softmax, logits, entropy = namespace["softmax"], namespace["logits"], namespace["entropy"]
    assert softmax(logits / 0.5) == pytest.approx(np.array(EXPECTED["softmax_temperature_half"]), abs=1e-12)
    assert softmax(logits / 2.0) == pytest.approx(np.array(EXPECTED["softmax_temperature_two"]), abs=1e-12)
    spreads = [entropy(softmax(logits / temperature)) for temperature in (0.2, 0.5, 1.0, 2.0, 5.0)]
    assert spreads == sorted(spreads)
    assert [round(float(value), 2) for value in spreads] == [0.40, 1.45, 1.96, 2.89, 3.80]
    assert spreads[-1] < math.log2(16) == 4
    # 온도 T로 나누는 것은 확률을 1/T제곱해서 다시 나누는 것과 같다.
    probabilities = softmax(logits)
    for temperature in (0.5, 2.0):
        powered = probabilities ** (1 / temperature)
        assert softmax(logits / temperature) == pytest.approx(powered / powered.sum())
    # 본문의 손 계산: T = 0.5이면 제곱. 0.438² = 0.192, 0.219² = 0.048, 0.110² = 0.012.
    assert 0.438**2 == pytest.approx(0.192, abs=5e-4)
    assert 0.219**2 == pytest.approx(0.048, abs=5e-4)
    assert 0.192 / (0.192 + 2 * 0.048 + 0.012) == pytest.approx(0.64)
    assert softmax(logits / 0.5).max() == pytest.approx(0.64, abs=5e-3)


def test_filtering(run_chapter):
    namespace = run_chapter("ch34")
    keep_top_k, keep_top_p, after_today = namespace["keep_top_k"], namespace["keep_top_p"], namespace["after_today"]
    top_three = keep_top_k(after_today, 3)
    assert sorted(np.flatnonzero(top_three).tolist()) == EXPECTED["top_three"]
    assert top_three.sum() == pytest.approx(1)
    # 본문의 손 계산: 0.438 / (0.438 + 0.219 + 0.219) = 0.438 / 0.876 = 0.5.
    assert 0.438 / 0.876 == pytest.approx(0.5)
    assert top_three.max() == pytest.approx(0.5, abs=1e-3)
    # top-p 0.9: 0.438 + 0.219 + 0.219 = 0.876 < 0.9라서 넷째(0.110)까지 넣어 0.986.
    assert 0.438 + 0.219 + 0.219 == pytest.approx(0.876)
    assert 0.876 + 0.110 == pytest.approx(0.986)
    nucleus = keep_top_p(after_today, 0.9)
    assert int(np.sum(nucleus > 0)) == 4 and nucleus.sum() == pytest.approx(1)
    assert int(np.sum(keep_top_p(after_today, 0.4) > 0)) == 1
    assert int(np.sum(keep_top_p(after_today, 0.85) > 0)) == 3
    assert int(np.sum(keep_top_p(after_today, 1.0) > 0)) == 16
    # 확률이 한 토큰에 몰린 분포에서는 top-p가 스스로 적게 남긴다.
    peaked = namespace["softmax"](namespace["logits"] / 0.2)
    assert int(np.sum(keep_top_p(peaked, 0.9) > 0)) == 1
    assert int(np.sum(keep_top_k(peaked, 3) > 0)) == 3


def test_generation(run_chapter):
    namespace = run_chapter("ch34")
    generate, sentences = namespace["generate"], namespace["sentences"]
    # 늘 1등만 고르면 같은 문장만 나온다.
    assert {generate(np.random.default_rng(seed), top_k=1) for seed in range(5)} == {"나는 오늘 수학을 공부했다"}
    # top-p로 뽑은 문장은 말이 되는 조각으로만 이루어진다: 모든 이웃 쌍이 말뭉치에 있던 쌍이다.
    counts, encode = namespace["counts"], namespace["encode"]
    generator = np.random.default_rng(1)
    produced = {generate(generator, top_p=0.9) for _ in range(200)}
    for sentence in produced:
        numbers = encode(sentence)
        assert all(counts[before, after] > 0 for before, after in zip(numbers[:-1], numbers[1:])), sentence
    # 그러면서도 말뭉치에 없던 새 문장이 나온다.
    assert len(produced - set(sentences)) > 0
    assert "너는 영화를 봤다" not in sentences


def test_perplexity(run_chapter):
    namespace = run_chapter("ch34")
    perplexity, model, uniform = namespace["perplexity"], namespace["model"], namespace["uniform"]
    seen = perplexity("나는 오늘 수학을 공부했다", model)
    unseen = perplexity("너는 어제 커피를 마셨다", model)
    scrambled = perplexity("공부했다 수학을 오늘 나는", model)
    assert [round(float(value), 2) for value in (seen, unseen, scrambled)] == [1.77, 6.51, 794.06]
    # 고른 모델의 퍼플렉시티는 토큰의 수다.
    for sentence in ("나는 오늘 수학을 공부했다", "공부했다 수학을 오늘 나는"):
        assert perplexity(sentence, uniform) == pytest.approx(16)
    # 본문의 손 계산: −log의 평균 (0.693 + 1.386 + 2.079) / 3 = 1.386, e^1.386 = 4.
    assert (0.693 + 1.386 + 2.079) / 3 == pytest.approx(1.386)
    assert math.exp(1.386) == pytest.approx(4, abs=5e-3)
    assert (0.5 * 0.25 * 0.125) ** (1 / 3) == pytest.approx(0.25)
    # PyTorch: 퍼플렉시티는 교차 엔트로피 손실의 지수다.
    after_today = namespace["after_today"]
    ours = math.exp(-np.mean(np.log(after_today[[7, 14, 9]])))
    assert ours == pytest.approx(EXPECTED["perplexity"], abs=1e-10)
    assert math.exp(EXPECTED["cross_entropy"]) == pytest.approx(EXPECTED["perplexity"])


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch34")
    softmax, logits, entropy = namespace["softmax"], namespace["logits"], namespace["entropy"]
    keep_top_k, keep_top_p = namespace["keep_top_k"], namespace["keep_top_p"]
    # ch34_decoding의 처음 값(T = 1, 거르지 않음)과, T = 0.5에 top-p 0.9를 건 값.
    assert (round(float(entropy(softmax(logits))), 3), round(float(2 ** entropy(softmax(logits))), 2)) == (1.962, 3.9)
    cooled = keep_top_p(softmax(logits / 0.5), 0.9)
    assert np.round(np.sort(cooled)[::-1][:4], 3).tolist() == FIGURE_VALUES
    assert int(np.sum(cooled > 0)) == 3
    # 본문의 안내: 온도 3에서는 top-p 0.9로도 13개가 남고, 온도 0.2에서는 하나만 남는다.
    assert int(np.sum(keep_top_p(softmax(logits / 3.0), 0.9) > 0)) == 13
    assert int(np.sum(keep_top_p(softmax(logits / 0.2), 0.9) > 0)) == 1
    assert int(np.sum(keep_top_k(softmax(logits / 3.0), 4) > 0)) == 4


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch34")
    softmax, keep_top_k, keep_top_p = namespace["softmax"], namespace["keep_top_k"], namespace["keep_top_p"]
    # 1. 로짓 (2, 1, 0): 확률 (0.665, 0.245, 0.090). T = 0.5면 (0.867, 0.117, 0.016).
    assert softmax(np.array([2.0, 1.0, 0.0])) == pytest.approx([0.665, 0.245, 0.090], abs=5e-4)
    assert softmax(np.array([2.0, 1.0, 0.0]) / 0.5) == pytest.approx([0.867, 0.117, 0.016], abs=5e-4)
    # 2. (0.5, 0.3, 0.15, 0.05)에 top-k 2: (0.625, 0.375). top-p 0.9: 셋을 남겨 (0.526, 0.316, 0.158).
    distribution = np.array([0.5, 0.3, 0.15, 0.05])
    assert keep_top_k(distribution, 2) == pytest.approx([0.625, 0.375, 0, 0])
    assert keep_top_p(distribution, 0.9) == pytest.approx([0.526, 0.316, 0.158, 0], abs=5e-4)
    # 3. 확률 0.5, 0.5, 0.125, 0.125의 퍼플렉시티는 4.
    assert math.exp(-np.mean(np.log([0.5, 0.5, 0.125, 0.125]))) == pytest.approx(4)
    # 4. 단어가 5만 개인 모델의 퍼플렉시티 20: 손실은 log 20 = 3.0, 처음에는 log 50000 = 10.8.
    assert math.log(20) == pytest.approx(3.0, abs=5e-3)
    assert math.log(50_000) == pytest.approx(10.8, abs=0.05)
    # 5. 더해 주는 0.01 없이 횟수만으로 만든 모델은 못 본 쌍('어제 커피를')에 확률 0을 준다.
    # 그 문장의 퍼플렉시티는 무한대다.
    counts, number_of = namespace["counts"], namespace["number_of"]
    unsmoothed = counts / np.maximum(counts.sum(axis=1, keepdims=True), 1)
    assert unsmoothed[number_of["어제"], number_of["커피를"]] == 0
    with np.errstate(divide="ignore"):
        assert math.isinf(namespace["perplexity"]("너는 어제 커피를 마셨다", unsmoothed))
