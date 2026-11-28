def both(event_a, event_b):
    return lambda outcome: event_a(outcome) and event_b(outcome)


narrowed = [outcome for outcome in outcomes if first_is_six(outcome)]
print("첫째가 6인 세계:", narrowed)
print("그 안에서 세면 P(합이 8 | 첫째가 6) =", probability(sum_is_eight, narrowed))

joint = probability(both(sum_is_eight, first_is_six))
print("P(합이 8, 첫째가 6) =", joint)
print("식으로 구하면 P(합이 8 | 첫째가 6) =", joint / probability(first_is_six))
