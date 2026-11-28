def constant(step, total, peak):
    return peak


def step_decay(step, total, peak):
    """전체의 3분의 1이 지날 때마다 10분의 1로."""
    return peak * 0.1 ** (3 * step // total)


def cosine(step, total, peak):
    """코사인 곡선의 반쪽을 따라 peak에서 0까지."""
    return peak * 0.5 * (1 + np.cos(np.pi * step / total))


def warmup_cosine(step, total, peak, warmup=100):
    """warmup걸음 동안 곧게 올라갔다가, 남은 걸음 동안 코사인으로 내려온다."""
    if step < warmup:
        return peak * (step + 1) / warmup
    return cosine(step - warmup, total - warmup, peak)


print("걸음   상수   계단   코사인  워밍업+코사인")
for step in [0, 50, 99, 100, 250, 400, 499]:
    values = [schedule(step, 500, 0.1) for schedule in (constant, step_decay, cosine, warmup_cosine)]
    print(f"{step:3d}  " + "  ".join(f"{value:.4f}" for value in values))
