import random
import matplotlib.pyplot as plt

inside = 0
total = 0

plt.ion()  # Turn on interactive mode
fig, ax = plt.subplots()

ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.set_aspect('equal', adjustable='box')

for _ in range(1000):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    total += 1

    if x**2 + y**2 <= 1:
        inside += 1
        ax.scatter(x, y, color='indigo', s=5)
    else:
        ax.scatter(x, y, color='orange', s=5)

    # Update π estimate
    pi_estimate = 4 * inside / total
    ax.set_title(f"Monte Carlo Simulation of Pi\nπ ≈ {pi_estimate:.5f}")

    plt.pause(0.01)  # Controls animation speed

plt.ioff()
plt.show()

