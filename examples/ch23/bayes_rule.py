def posterior(prior, likelihood, false_alarm):
    """증거를 본 뒤의 확률. 베이즈 정리 그대로다."""
    evidence = likelihood * prior + false_alarm * (1 - prior)
    return likelihood * prior / evidence


once = posterior(prevalence, sensitivity, false_positive_rate)
twice = posterior(once, sensitivity, false_positive_rate)

print("검사 전            :", prevalence)
print("양성이 한 번 나온 뒤:", round(once, 4))
print("양성이 두 번 나온 뒤:", round(twice, 4))
