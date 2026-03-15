#U‑238 → Th‑234 → Pa‑234m → U‑234

import numpy as np

#these are not the real timescales since theyre huge- these are smaller ones for plotting
lambda1 = 0.3   # fast-ish
lambda2 = 0.1   # slower
lambda3 = 0.05  # even slower

time = np.linspace(0, 10, 1000) #thousand numbers between 0 and 10

N0 = 1000 #number of starting atoms

# initial populations for the decay chain
N1 = N0          # U-238 (start full)
N2_chain = 0     # Th-234
N3_chain = 0     # Pa-234m
N4_chain = 0     # U-234

# lists to store chain results
N1_list = []
N2_list = []
N3_list = []
N4_list = []

dt = time[1] - time[0]

# simulate the decay chain
for t in time:
    dN1 = -lambda1 * N1 * dt
    dN2 = (lambda1 * N1 - lambda2 * N2_chain) * dt
    dN3 = (lambda2 * N2_chain - lambda3 * N3_chain) * dt
    dN4 = lambda3 * N3_chain * dt

    N1 += dN1
    N2_chain += dN2
    N3_chain += dN3
    N4_chain += dN4

    N1_list.append(N1)
    N2_list.append(N2_chain)
    N3_list.append(N3_chain)
    N4_list.append(N4_chain)

# Monte Carlo random decay simulation for U-238
random_decay = N0
random_values = []

# probability per small time step
p = lambda1 * (time[1] - time[0])

for t in time:
    decayed = np.random.binomial(random_decay, p)
    random_decay -= decayed
    random_values.append(random_decay)

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
fig.patch.set_facecolor("#ffc3ec")   # figure background
ax.set_facecolor("#fee9ff")          # plot area background

# ⭐⭐⭐ PLOT THE DECAY CHAIN ⭐⭐⭐
ax.plot(time, N1_list, color="black", label="U-238")
ax.plot(time, N2_list, color="purple", label="Th-234")
ax.plot(time, N3_list, color="blue", label="Pa-234m")
ax.plot(time, N4_list, color="green", label="U-234")

# ⭐ Monte Carlo curve for U-238
ax.plot(time, random_values, color="cyan", alpha=0.6, label="random decay (U-238)")

# labels, title, grid
ax.set_xlabel("time, s")
ax.set_ylabel("number of atoms")
ax.set_title("radioactive decay simulation", fontweight="bold")
ax.grid(True)

ax.legend()
plt.show()
