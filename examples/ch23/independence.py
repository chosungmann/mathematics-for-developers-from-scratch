def second_is_even(outcome):
    return outcome[1] % 2 == 0


def check_independence(event_a, event_b):
    together = probability(both(event_a, event_b))
    product = probability(event_a) * probability(event_b)
    print(f"  함께 일어날 확률 {together}, 각자의 확률을 곱한 값 {product}")
    print("  독립인가:", together == product)


print("첫째가 6, 둘째가 짝수")
check_independence(first_is_six, second_is_even)
print("첫째가 6, 합이 8")
check_independence(first_is_six, sum_is_eight)
