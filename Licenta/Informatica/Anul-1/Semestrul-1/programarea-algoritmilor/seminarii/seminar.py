
#problema 1

def cautare(L):
    n=len(L)+1
    L=L.sort()
    for i in range(n-1):
        if L[i]!=i+1:
            return i+1
    return n
L=[]

#best solution: faci xor intre L si multimea tuturor elementelor de la 1-n, rezultatul o sa fie elementul lipsa

def xor(L):
    neutru=0
    for elem in range(len(L)):
        neutru^=elem^L[elem]

#problema 2

def iner(M):
    m1=set(M[0])
    for linie in M:
        m1=set(linie)&m1
    return m1

#problema 3

s="treime"
t="emerit"
ds={}
for litera in s:
    if litera not in ds:  # not in--> O(1)
        ds[litera]=1
    else:
        ds[litera]+=1
    # toata complexitatea e O(n)

    #--sau--
ds={}
ds[litera]=ds.get(litera,0)+1


ds={chr(litera):0 for x in range(ord('a'), ord('z')+1)}
for litera in s:
    ds[litera]+=1

#---greedy---


#1)
import queue

priorityque=queue.PriorityQueue()
#       MIN-HEAP
L=[]

for x in L:
    priorityque.put(x)

total=0
while priorityque.size()>1:
    min1=priorityque.get()
    min2=priorityque.get()
    total+=min1+min2
    priorityque.put(min1+min2)

print(total, priorityque.get())