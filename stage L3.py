import numpy as np
from scipy.stats import unitary_group
import matplotlib.pyplot as plt

np.set_printoptions(precision=4, suppress=True)
N = 7
bin = [[1,0],[0,1]]
nombreit = 1000
vector= []
def affichage_ket(vect):
    taille = len(vect)
    ket ="|"
    for i in range(taille):
        ket = ket + f"{vect[i]}"  
    ket = ket + ">"
    return(ket)

def affichage_m(mat):
    ligne= len(mat)
    for i in range (ligne):
        print(mat[i])

def rangement():
    a = []
    text = []
    for i in range (2**N):
        b = []
        n = i
        text_c = []
        for k in range(N-1,-1,-1):
            if(n>= 2**k):
                b.append(bin[1])
                text_c.append(1)
                n = n - 2**k
            else:
                b.append(bin[0])
                text_c.append(0)
        a.append(b)
        text.append(text_c)
    return(a,text)

def rangement_mat(a):
    a_m =[]
    for i in range (2**N):
        coeff = a[i][0]
        for j in range(1,N):
            coeff = np.kron(coeff,a[i][j])
        a_m.append(coeff)
    return a_m   



a,categories = rangement()
a_m = rangement_mat(a)
proba = [0] * 2**N
proba[0] = 1
u = unitary_group.rvs(2**N)
psi = bin[0]
for i in range (1,N):
    psi = np.kron(psi,bin[0])
for j in range(nombreit):
    proba_l = []
    for i in range (len(a_m)):
        recherche  =  a_m[i]
        prob= float(abs(np.dot(recherche.conj().T,np.dot(u,psi))) ** 2)
        proba_l.append(prob)
    psi = np.dot(u,psi)
    for i in range(len(proba)):
        proba[i] = proba[i] + proba_l[i]

for i in range (len(proba)):
    proba[i] = proba[i]/nombreit
for i in range (2**N):
    vector.append(affichage_ket(categories[i]))
print(vector)
print(f"les probabilités des états sont {proba}")

x = np.arange(len(a_m))
plt.bar(x,proba)
plt.xticks(x, vector)
plt.title('Probabilité des états')
plt.xlabel("états")
plt.ylabel("Probabilité")
plt.legend()
plt.show()