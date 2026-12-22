#tutoriatu 2 cu greedy

#3

with open("C:/faculta/pa/py/input.txt") as timpi_proiecte:
    nr_proiecte=timpi_proiecte.readline()
    timpi=[x for x in timpi_proiecte.readline().split()]
    contor=0
    pereche=[]
    for proc in timpi:
        contor+=1
        pereche.append((int(proc),contor))
    pereche.sort(key=lambda t:t[0])
# for i in pereche:
#     print(i)



#4

with open("C:/faculta/pa/py/input.txt") as eureni:
    suma,n,putere=eureni.readline().split()
    suma_bancnote=0
    suma=int(suma)
    bancnote=[int(putere)**i for i in range(int(n)+1,-1,-1) if int(putere)**i<int(suma)]
    for bani in bancnote:
        suma_bancnote+=suma//int(bani)


        # with open("C:/faculta/pa/py/input.txt",'wa') as valuta:
        #     valuta.write('\n')
        #     valuta.write(f"{int(bani),suma//int(bani)}\n")


        suma=suma-(suma//int(bani))*int(bani)

#print(suma_bancnote)


#5




