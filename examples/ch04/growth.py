thickness_in_millimeters = 0.1

for folds in [10, 20, 30, 42]:
    millimeters = thickness_in_millimeters * 2**folds
    kilometers = millimeters / 1_000_000
    print(f"{folds}번 접으면 {kilometers:,.4f} km")
