"""20장: 미니배치, 모멘텀, Adam에 관한 본문의 숫자와 그림이 쓰는 식을 확인한다."""

import numpy as np
import pytest


def test_minibatch_gradients_average_to_the_full_gradient(run_chapter):
    namespace = run_chapter("ch20")
    gradient, xs, ys = namespace["gradient"], namespace["xs"], namespace["ys"]
    full = gradient(0.0, 0.0, xs, ys)
    generator = np.random.default_rng(1)
    spreads = {}
    for batch_size in (10, 100):
        estimates = np.array(
            [gradient(0.0, 0.0, xs[chosen], ys[chosen]) for chosen in (generator.choice(1000, size=batch_size, replace=False) for _ in range(4000))]
        )
        assert estimates.mean(axis=0) == pytest.approx(full, abs=0.05)
        spreads[batch_size] = estimates.std(axis=0)
    # 배치를 10배로 키우면 흩어진 정도는 약 1/3(= 1/sqrt(10))로 준다.
    ratio = spreads[10] / spreads[100]
    assert ratio == pytest.approx(np.sqrt(10), rel=0.15)
    # 데이터 전부를 쓰면 흩어짐이 없다.
    assert gradient(0.0, 0.0, xs[::-1], ys[::-1]) == pytest.approx(full)


def test_sgd_loop_reaches_the_line(run_chapter):
    namespace = run_chapter("ch20")
    # 데이터는 y = 2x + 1에 표준편차 0.1의 잡음을 더한 것이다.
    assert namespace["w"] == pytest.approx(2, abs=0.05)
    assert namespace["b"] == pytest.approx(1, abs=0.02)
    # 손실은 잡음의 분산 0.01 근처에서 더 내려가지 않는다.
    assert namespace["loss"] == pytest.approx(0.01, abs=0.002)
    assert 1000 // 20 == 50


def test_momentum_by_hand(run_chapter):
    velocities = run_chapter("ch20")["velocities"]
    assert velocities([1, 1, 1]) == [1.0, 1.9, 2.71]
    assert velocities([1, -1, 1, -1]) == [1.0, -0.1, 0.91, -0.181]
    # 같은 쪽으로 오래 가면 1 / (1 - 0.9) = 10배.
    assert velocities([1] * 200)[-1] == pytest.approx(10, abs=1e-3)
    assert 1 / (1 - 0.9) == pytest.approx(10)


def test_optimizers_on_the_valley(run_chapter):
    namespace = run_chapter("ch20")
    steps, plain, momentum, adam = (namespace[name] for name in ("steps_until_close", "plain", "momentum", "adam"))
    assert steps(plain(0.039)) == 112
    assert steps(plain(0.041)) == "발산"
    assert steps(momentum(0.01)) == 61
    assert [steps(adam(rate)) for rate in (0.05, 0.1, 0.5)] == [79, 66, 66]
    # 경사 하강법은 가파른 방향의 가파르기 50 때문에 학습률이 2 / 50 = 0.04를 넘으면 발산한다.
    assert abs(1 - 0.039 * 50) < 1 < abs(1 - 0.041 * 50)


def test_adam_first_step_ignores_the_size_of_the_gradient(run_chapter):
    adam = run_chapter("ch20")["adam"]
    for scale in (1e-3, 1.0, 1e3):
        moved = adam(0.1)(np.zeros(2), np.array([scale, -3 * scale]), {}, 1)
        assert moved == pytest.approx([-0.1, 0.1], rel=1e-4)
    # 손 계산: 첫 걸음에서 보정한 평균은 g, 보정한 제곱 평균은 g^2.
    g = 4.0
    mean = (1 - 0.9) * g / (1 - 0.9**1)
    square = (1 - 0.999) * g**2 / (1 - 0.999**1)
    assert mean == pytest.approx(g) and square == pytest.approx(g**2)


def test_race_figure_update_rules():
    # 움직이는 그림 ch20_race는 아래 세 규칙을 쓴다. 길쭉한 골짜기 0.5x^2 + 4y^2 에서
    # 20걸음 간 자리를 여기서 같은 규칙으로 계산해, 그림을 확인할 때 대조할 값을 고정한다.
    def gradient(p):
        return np.array([p[0], 8 * p[1]])

    start = np.array([-2.5, 1.5])
    p = start.copy()
    for _ in range(20):
        p = p - 0.1 * gradient(p)
    assert p == pytest.approx([-2.5 * 0.9**20, 1.5 * 0.2**20])
    p, velocity = start.copy(), np.zeros(2)
    for _ in range(20):
        velocity = 0.9 * velocity + gradient(p)
        p = p - 0.02 * velocity
    assert p == pytest.approx([0.6767, -0.2178], abs=1e-3)
    p, mean, square = start.copy(), np.zeros(2), np.zeros(2)
    for step in range(1, 21):
        g = gradient(p)
        mean = 0.9 * mean + 0.1 * g
        square = 0.999 * square + 0.001 * g**2
        p = p - 0.2 * (mean / (1 - 0.9**step)) / (np.sqrt(square / (1 - 0.999**step)) + 1e-8)
    assert p == pytest.approx([0.498, -0.3203], abs=1e-3)


def test_exercise_solutions(run_chapter):
    velocities = run_chapter("ch20")["velocities"]
    assert 50_000 // 100 == 500 and 500 * 10 == 5000
    assert velocities([2, 2, 2], beta=0.5) == [2.0, 3.0, 3.5]
    assert 2 / (1 - 0.5) == 4
