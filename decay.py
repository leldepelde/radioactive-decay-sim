import numpy as np

time =np.linspace(0, 10, 1000) #thousand numbers between 0 and 10

N0 = 1000 #number of starting atoms

decay_constant = 0.3 #how fast the atoms decay (speed knob lol)
half_life = np.log(2) / decay_constant # for the half life markers


N = N0 * np.exp(-decay_constant*time) 
#-decay_constant*time = list of all the numbers

print(N[:10]) #prints the first 10 values

print("N at t=0  :", N[0])
print("N at t=1  :", N[100])   # about 1 second (since 100/1000 of the way)
print("N at t=5  :", N[500])   # about 5 seconds
print("N at t=10 :", N[-1])    # last value

import matplotlib.pyplot as plt

import matplotlib.pyplot as plt

fig, ax = plt.subplots()
fig.patch.set_facecolor("#ffc3ec")   # figure background
ax.set_facecolor("#fee9ff")          # plot area background

#second isotope

decay_constant2 = 0.1
N2 = N0 * np.exp(-decay_constant2 * time)

ax.plot(time, N2, color="purple", label="slow decay")
ax.plot(time, N, color="black", label="fast decay")

#first isotope !

ax.plot(time, N, color="black")
ax.set_xlabel("time, s")
ax.set_ylabel("number of atoms")
ax.set_title("radioactive decay simulation", 
             fontweight="bold")
ax.grid(True)

ax.axvline(half_life, color="red", linestyle="--", linewidth=2, label="half-life")

# half-life for slow isotope
half_life2 = np.log(2) / decay_constant2
ax.axvline(half_life2, color="green", linestyle="--", linewidth=2, label="half-life (slow)")


# Monte Carlo random decay simulation for the fast isotope
random_decay = N0
random_values = []

# probability per small time step
p = decay_constant * (time[1] - time[0])

for t in time:
    # number of atoms that decay in this step
    decayed = np.random.binomial(random_decay, p)
    random_decay -= decayed
    random_values.append(random_decay)

# plot the Monte Carlo curve
ax.plot(time, random_values, color="blue", alpha=0.6, label="random decay")



ax.legend()
plt.show()



