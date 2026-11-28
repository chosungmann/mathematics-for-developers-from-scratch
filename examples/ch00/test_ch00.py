"""0장: 손으로 정한 가중치의 신경망이 본문이 말하는 값을 내는지 확인한다."""

import pytest


def test_network_computes_exclusive_or(run_chapter):
    network = run_chapter("ch00")["network"]
    assert [network(0, 0), network(0, 1), network(1, 0), network(1, 1)] == [0, 1, 1, 0]


def test_hand_calculation_for_one_one(run_chapter):
    # 본문의 손 계산: 입력 (1, 1)에서 h1 = 2, h2 = 1, y = 2 - 2 = 0.
    relu = run_chapter("ch00")["relu"]
    hidden1 = relu(1 * 1 + 1 * 1 + 0)
    hidden2 = relu(1 * 1 + 1 * 1 - 1)
    assert (hidden1, hidden2, 1 * hidden1 - 2 * hidden2) == (2, 1, 0)


def test_error_is_zero_only_at_the_right_weight(run_chapter):
    error = run_chapter("ch00")["error"]
    assert error(-2.0) == 0
    assert error(-1.0) == 1


@pytest.mark.parametrize("weight", [-3.0, -2.5, -2.0, -1.5, -1.0, 0.0])
def test_error_follows_the_parabola_in_the_figure(run_chapter, weight):
    # 움직이는 그림 ch00_error는 오차를 (2 + w)^2 으로 그린다. 네 입력 가운데
    # (1, 1)만 h2가 0이 아니어서 가중치의 영향을 받기 때문이다.
    error = run_chapter("ch00")["error"]
    assert error(weight) == pytest.approx((2 + weight) ** 2)


def test_search_finds_the_weight(run_chapter):
    assert run_chapter("ch00")["best_weight"] == -2.0


def test_exercise_two_without_the_bend():
    # 연습 문제 2의 풀이: 꺾임을 없애면 출력은 2, 1, 1, 0이고 식은 2 - x1 - x2다.
    def network(x1, x2):
        hidden1 = 1 * x1 + 1 * x2 + 0
        hidden2 = 1 * x1 + 1 * x2 - 1
        return 1 * hidden1 - 2 * hidden2

    inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]
    assert [network(x1, x2) for x1, x2 in inputs] == [2, 1, 1, 0]
    assert all(network(x1, x2) == 2 - x1 - x2 for x1, x2 in inputs)
