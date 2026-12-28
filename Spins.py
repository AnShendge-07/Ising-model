import numpy as np
import matplotlib.pyplot as plt
L = 32
T = 2
J = 1
MCS = 10000
spins = np.random.choice([-1,1], size = (L,L))
print(spins)
def Energy(spins):
    energy = 0
    for i in range(L):
        for j in range(L):
            energy += -J*spins[i,j]*(spins[(i+1)%L,j] + spins[i,(j+1)%L])
    return energy
def Calculate_dE(spins,i,j):
    neighbours = spins[(i+1)%L, j] + spins[(i-1)%L, j] + spins[(i, (j+1)%L)] + spins[i, (j-1)%L]
    dE= 2*J*spins[i,j]*neighbours
    return dE
energies = []
magnetisation = []
for step in range(MCS):
    for attempt in range(L*L):
        i = np.random.randint(0,L)
        j = np.random.randint(0,L)
        dE = Calculate_dE(spins, i, j)
        if (dE <= 0):
            spins[i,j] *= -1
        else:
            prob = np.exp(-dE/T)
            if (np.random.random() < prob):
                spins[i,j] *= -1
    energies.append(Energy(spins)/(L*L))
    magnetisation.append(np.mean(spins))
print("Final spin lattice:")
print(spins)

print("Final energy per spin:", energies[-1])
print("Final magnetisation:", magnetisation[-1])

# 7. Visualise the final spin configuration
plt.imshow(spins, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Spin")
plt.title("Final Ising Spin Configuration")
plt.show()

# 8. Plot energy and magnetisation
plt.figure()
plt.plot(energies)
plt.xlabel("Monte Carlo Steps")
plt.ylabel("Energy per spin")
plt.title("Energy vs Monte Carlo Steps")
plt.show()

plt.figure()
plt.plot(magnetisation)
plt.xlabel("Monte Carlo Steps")
plt.ylabel("Magnetisation")
plt.title("Magnetisation vs Monte Carlo Steps")
plt.show()
