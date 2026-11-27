import math

for i in range(21):
    for j in range(21):
        x, y = (i - 10) * 0.3, (j - 10) * 0.3
        print(f"{x:.1f},{y:.1f},{math.sin(math.hypot(x, y)):.4f}")
