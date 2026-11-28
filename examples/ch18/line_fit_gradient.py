xs = np.array([1.0, 2.0, 3.0])
ys = np.array([2.0, 4.0, 6.0])


def loss(w, b):
    predictions = w * xs + b
    return np.mean((predictions - ys) ** 2)


def loss_gradient(w, b):
    errors = w * xs + b - ys
    return np.array([np.mean(2 * errors * xs), np.mean(2 * errors)])


w, b = 0.0, 0.0
print("손실:", loss(w, b).round(4))
print("식으로 구한 그래디언트:", loss_gradient(w, b).round(4))
print("직접 잰 그래디언트    :", gradient(loss, w, b).round(4))

w, b = np.array([w, b]) - 0.05 * loss_gradient(w, b)
print("한 걸음 뒤: w =", w.round(4), " b =", b.round(4), " 손실", loss(w, b).round(4))
