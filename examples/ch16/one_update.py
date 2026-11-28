learning_rate = 1.0
new_weight = weight - learning_rate * loss_by_weight

print("가중치:", weight, "->", round(new_weight, 4))
print("손실  :", round(loss_for(weight), 4), "->", round(loss_for(new_weight), 4))
