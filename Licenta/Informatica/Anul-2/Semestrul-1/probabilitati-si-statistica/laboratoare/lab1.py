import numpy as np
import matplotlib.pyplot as plt

rosu=np.array([1,4,4,4,4,4])
verde=np.array([3,3,3,3,3,6])
negru=np.array([2,2,2,5,5,5])

N=int(1e5)

r=np.zeros(N)
v=np.zeros(N)
n=np.zeros(N)

for i in range(N):
    r[i]=rosu[np.random.randint(6)]
    v[i]=rosu[np.random.randint(6)]
    n[i]=rosu[np.random.randint(6)]

rosu_verde=np.sum(1*(r>v))/N
rosu_negru=np.sum(1*(r>n))/N


verde_rosu=np.sum(1*(v>r))/N
verde_negru=np.sum(1*(v>n))/N


negru_rosu=np.sum(1*(n>r))/N
negru_verde=np.sum(1*(n>v))/N






plt.figure()
plt.plot()
plt.show()
