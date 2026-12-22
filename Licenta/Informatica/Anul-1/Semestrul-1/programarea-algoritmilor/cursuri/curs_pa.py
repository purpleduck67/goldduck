
#1-merge_sort


def merge(L, st, mij,dr):
    i,j=st,mij+1
    aux=[]
    while i<=mij and j<=dr:
        if L[i]<L[j]:
            aux.append[L[i]]
            i+=1
        else:
            aux.append[L[j]]
            j+=1
    aux.extend[L[i:mij+1]]
    aux.extend[L[j:dr+1]]
    L[st:dr+1]=aux[:]

def mergesort(L,st,dr):
    if st<dr:
        mij=(st+dr)//2
        mergesort(L,st,mij)
        mergesort(L,mij+1,dr)
        merge(L,st,mij,dr)


# fie T(n) complexitatea
#      |
#      | 1 daca n=1
# T(n)=|
#      | 2*T(n/2)+n daca n>=2
#      |

# dem ca T(n) € O(n*log2n)



#2-quick_sort(K-th smallest value)
import random

def quickselect(T, k, f_pivot=random.choice):
    pivot=f_pivot(T)
    L=[x for x in T if x<pivot]
    E=[x for x in T if x==pivot]
    G=[x for x in T if x>pivot]
    if k<=len(L):
        quickselect(L,k,f_pivot)
    elif k<=len(L)+len(E):
        return E[0]
    else:
        return quickselect(G,k-len(L)-len(E),f_pivot)
    
# complexitate ideala

# T(n)=T(n/2)+n   => T(n) € O(n)


#metoda Greedy

# Principiul de optim
# Optimul global => Optime locale (A)
# Optime locale => Optim global (F/A)

# forma unui alg greedy
# 1) stabilesti un criteriu de selectie pt un elem x din A 
# 2) dem matematic corectitudinea crit de selectie 
# 3) (optinal) sortam convenabil elementele multimii A
# 4) 
    # S=[]
    # for x in A:
    #     if verif_crit(x):
    #         S.append(x)
    # complexitate: O(n*log2n -> pas3  +  n -> pas4)


