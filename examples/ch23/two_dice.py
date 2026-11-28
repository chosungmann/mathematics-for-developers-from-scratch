from fractions import Fraction

outcomes = [(first, second) for first in range(1, 7) for second in range(1, 7)]


def probability(event, world=outcomes):
    """world 안에서 event가 일어나는 결과의 비율."""
    return Fraction(sum(event(outcome) for outcome in world), len(world))


def sum_is_eight(outcome):
    return outcome[0] + outcome[1] == 8


def first_is_six(outcome):
    return outcome[0] == 6


print("가능한 결과의 수:", len(outcomes))
print("P(합이 8)   =", probability(sum_is_eight))
print("P(첫째가 6) =", probability(first_is_six))
