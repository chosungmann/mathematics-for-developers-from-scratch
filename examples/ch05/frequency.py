positions = np.arange(6)

fast = np.sin(positions)
slow = np.sin(positions / 10)

for position in positions:
    print(f"위치 {position}: 빠른 물결 {fast[position]:6.3f}, 느린 물결 {slow[position]:6.3f}")
