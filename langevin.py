import matplotlib.pyplot as plt
import numpy as np

t, x, msd = np.loadtxt("gamma100_2.dat", unpack=True)
t1, x1, msd1 = np.loadtxt("gamma100_10.dat", unpack=True)
t2, x2, msd2 = np.loadtxt("gamma100_34.dat", unpack=True)
t3, x3, msd3 = np.loadtxt("gamma100_67.dat", unpack=True)
t4, x4, msd4 = np.loadtxt("gamma001_2.dat", unpack=True)
t5, x5, msd5 = np.loadtxt("gamma001_10.dat", unpack=True)
t6, x6, msd6 = np.loadtxt("gamma001_34.dat", unpack=True)
t7, x7, msd7 = np.loadtxt("gamma001_67.dat", unpack=True)
t8, x8, msd8 = np.loadtxt("nwalks1.dat", unpack=True)
t9, x9, msd9 = np.loadtxt("nwalks2.dat", unpack=True)
t10, x10, msd10 = np.loadtxt("nwalks3.dat", unpack=True)

dati=[1,2,3,4]
colori=["b", "rebeccapurple", "cyan", "deeppink"]
gamma=[1,2,0.5,1]
cost=[1,1,1,2]
for d,c,g,k in zip(dati, colori, gamma, cost):
    t0, msd0 = np.loadtxt(f"diff{d}.dat", usecols=(0,2), unpack=True)
    plt.loglog(t0[1:], msd0[1:], color=c, label=f"(gamma, KbT)=({g},{k})")
plt.xlabel("Tempo (s)")
plt.ylabel("MSD (m^2)")
plt.grid()
plt.legend()
plt.title("MSD vs t con gamma e KbT diversi")
plt.show()
    
    

plt.figure()
plt.plot(t, x, "g", label="seed=2")
plt.plot(t1, x1, "cyan", label="seed=10")
plt.plot(t2, x2, "deeppink", label="seed=34")
plt.plot(t3, x3, "m", label="seed=67")
plt.xlabel("Tempo (s)")
plt.ylabel("Posizione (m)")
plt.grid()
plt.legend()
plt.title(r"Traiettoria di 1 particella con $\gamma=100$")

plt.figure()
plt.plot(t4, x4, "g", label="seed=2")
plt.plot(t5, x5, "cyan", label="seed=10")
plt.plot(t6, x6, "deeppink", label="seed=34")
plt.plot(t7, x7, "m", label="seed=67")
plt.xlabel("Tempo (s)")
plt.ylabel("Posizione (m)")
plt.grid()
plt.legend()
plt.title(r"Traiettoria di 1 particella con $\gamma=0.01$")


y1 = t10*t10
y2 = 2*t10
id = np.argmin(np.abs(y1[1:]-y2[1:]))
x_int = t10[id]
y_int = y1[id]

plt.figure()
plt.loglog(t10, msd10, "deeppink", label="MSD")
plt.plot(t10, y1, "b--", linewidth="0.7", label=(r"MSD = $v_0^2 * t^2$"))
plt.plot(t10, y2, "g--",  linewidth="0.7", label=(r"MSD = $2Dt$"))
plt.plot(x_int, y_int, "m*", label=f"t={x_int:.3f}")
plt.xlabel(r"Tempo (s)")
plt.ylabel(r"$MSD$ ($m^2$)")
plt.grid()
plt.legend()
plt.title(r"$MSD$ in funzione del tempo in scala doppio logaritmica")
plt.show()

