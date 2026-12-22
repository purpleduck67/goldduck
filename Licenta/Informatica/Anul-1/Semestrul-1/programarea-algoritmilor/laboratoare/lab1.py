#examen curs pa sub1 a)
# def consoane_comune(*argv):
#     nr=1
#     maxim=1
#     multime_total_consoane=[]
#     for cuvinte in argv:
#         multime_consoane=set(cuvinte)
#         for vocala in 'aeiou':
#             multime_consoane.discard(vocala)
#         if multime_consoane not in multime_total_consoane:    
#             multime_total_consoane.append(multime_consoane)
#             nr=1
#         else:
#             nr+=1
#             if nr >= maxim:
#                 maxim=nr
#     print(maxim)
# consoane_comune("este","stea","teste","are","era")

#b)

# prefix_5=[]
# bun=True
# lista_numere=[800,246,153,12]
# prefix_5=[numar for numar in lista_numere  if '5' not in str(numar) and '0' not in str(numar)]
# print(prefix_5)



# #sub2 1
# nr_masini_input=int(input())
# masini=[int(x) for x in input().split()]
# masini=list(enumerate(masini, 1))
# masini.sort(key=lambda x: x[1])

# print(masini)
# nr_canistre_input=int(input())
# canistre=[int(x) for x in input().split()]
# canistre=list(enumerate(masini, 1))
# canistre.sort(key=lambda x: x[1])
# nr_masini=0
# i=0
# for canistra in canistre:
#     if canistra[1]>=masini[1]:
#         nr_masini+=1
#         i+=1
#         print(canistra[0], masini[0])
# print(nr_masini)

#sub4 bkt

# n=int(input())
# p=int(input())
# numere=0
# for numar in range(10**(n-1), 10**n):
#     aux=numar
#     aparitie=[0]*10
#     prev=None
#     bun=True
#     while aux and bun==True:
#         cifra=aux%10
#         if cifra==0:
#             bun=False
#         elif cifra==prev:
#             bun=False
#         else:
#             aparitie[int(cifra)]+=1
#             if aparitie[int(cifra)]>p:
#                 bun=False
#             else:
#                 prev=int(cifra)
#                 aux//=10
#     if bun:
#         print(numar, end=" ")
#         numere+=1
# print(numere)
        











#                                               examen colocviu varianta 1
#1)
#import time
# def verificare_numar(numar):
#     aux=int(numar)
#     counter=0
#     while aux:
#         if aux%10==len(numar):
#             counter+=1
#         aux//=10
#     if counter>=2:
#         return False
#     else:
#         return True
 
# linii=[]
# with open("input.txt") as file:
#     for linie in file:
#         elemente=linie.split()
#         vida=True
#         for numar in elemente:
#             if verificare_numar(numar):
#                     linii.append(numar+" ")
#                     vida=False
#         if vida==False:
#            linii.append('\n')
       
# with open("output.txt" , 'w') as output:
#      output.writelines(linii)

# 333 52 4342 123
# 303 4044 331 53855
# 22 330 4554 338
# 56789 431 2536 10
# 27 323 133 1758

#2)
# 1,(2,3),1,4,(5,2)
# 2,3,4,5,6
# (1,7),4,5
# 1,2,(3,4),5,6,(1,7),(2,3)
# sir=""
# with open("input.txt") as file:
#     linii=file.readlines()
#     for linie in linii:
#         linie=linie.strip()
#         for numar in linie.split(","):
#             #print(numar)
#             numar=numar.strip()


#             if numar[:1]=='(':
#                 magic_nr=numar[-1:]
#             elif numar[-1:]==')':
#                 sir+=(magic_nr+',')*int(numar[:1])
#             else:
#                 sir+=numar+','
#         sir=sir[:-1]
#         sir+='\n'
# print(sir)

#3)

# zboruri={}
# with open("input.txt") as file:
#     linii=file.readlines()
#     for linie in linii:
#         linie=linie.strip()
#         if not linie:
#             continue
#         chunk=linie.split(',')

#         nume_companie=chunk[0].strip()

#         ruta=chunk[1].strip().split('->')
#         oras_plecare=ruta[0].strip()
#         oras_sosire=ruta[1].strip()

#         distanta=int(chunk[2].strip())

#         ore=chunk[3].strip().split(" ")
        
#         if nume_companie not in zboruri.keys():
#             zboruri[nume_companie]={}

#         if oras_plecare not in zboruri[nume_companie]:
#             zboruri[nume_companie][oras_plecare]=[]


#         zboruri[nume_companie][oras_plecare].append(distanta)
#         zboruri[nume_companie][oras_plecare].append(ore)
# from  pprint import * 
# pprint(zboruri)

# companii=["Tarom"]
# orase=["Bucuresti", "Iasi"]
# for companie in companii:
#     for oras in orase:
#         lista=zboruri[companie][oras]
#         for zbor in lista:
#             if len(zbor["ore"]) >=3:
#                 zbor["ore"].pop()
        
#         #print(zboruri[companie][oras])



#                                               examen colocviu varianta 2

#1

# with open("input.txt") as file, open("output.txt", 'w') as output_file:
#     linie_matrice=file.readlines()
#     for elemente in linie_matrice:
#         elemente.strip()
#         negativ=False
#         linie=""
#         for numar in elemente.split():
#             numar=int(numar)
#             if numar != abs(numar):
#                 linie+='0 '
#                 linie+=str(abs(numar))+" "
#                 negativ=True
#             else:
#                 linie+=str(numar)+" "
#         linie+='\n'
#         if negativ:
#             output_file.write(linie)

# 23 -14 -5 923
# -11 2 -65 55
# 582 46 73 12
# 90 442 15 3
# 18 -4 -2 -53
    
#2

# with open("input.txt") as file:
#     linie=file.readlines()
#     for element in linie:
#         prev=0
#         contor=1
#         for cifra in element:
#             if prev==0:
#                 prev=cifra
#                 continue
#             if prev==cifra:
#                 contor+=1
#             if prev!=cifra:
#                 if contor==1:
#                     print(prev,end=",")
#                 else:
#                     print((int(prev),contor), end=",")
#                 prev=cifra
#                 contor=1
#         print('\n')
#     print(prev ,contor, cifra)

# 12221455
# 23456
# 111111145
# 123333561111111222
# 1223334444555556


#3

# with open("input.txt") as file:
#     lines=file.readlines()
#     companii={}
#     for line in lines:
#         line=line.strip().split('#')
#         #print(line)
#         if "Companie:" in line[0]:
#             companie=line[0][10:]

#             if companie not in companii:
#                 companii[companie]={}
#         #print(companie)
#         else:
#             oras_plecare=line[0].split("->")[0]
#             if oras_plecare not in companii[companie]:
#                 companii[companie][oras_plecare]=[]

#             companii[companie][oras_plecare].append(line[1].strip().split())
#             companii[companie][oras_plecare].append(line[2].strip())
#     print(companii)


# for info in companii["Transferoviar"]["Iasi"]:
#     ore_plecare=info[0]
#     #print(ore_plecare)
#     #print(info[1])
#     # if ore_plecare<"08:00":
#     #     print(ore_plecare[0])

#                                           colocviu varianta 3
#1


# with open("input.txt") as file, open("output.txt", 'w') as outfile:
#     linie=file.readlines()
#     minim_pal=0
#     matrice=[]
#     for elemente in linie:
#         linie_output=[]
#         numere=elemente.split()
#         pal_per_linie=len(numere)
#         for i in range(len(numere)):
#             numar=numere[i]
#             if numar==numar[::-1]:
#                 pal_per_linie-=1
#             else:
#                 linie_output.append(numar)
#         if pal_per_linie>minim_pal:
#             minim_pal=pal_per_linie
#         matrice.append(linie_output)

#     for alta_linie in matrice:
#         nr_zerouri = minim_pal - len(alta_linie)
#         alta_linie.extend([0] * nr_zerouri)
#         linie_text=" ".join(map(str, alta_linie))
#         outfile.write(linie_text+'\n')
# 11 343 57 222
# 48 100 521 303
# 77 82 949 25
# 1 88 262 505
        
#2
# with open("input.txt") as file:
#     linii=file.readlines()
#     for linie in linii:
#         linie.strip()
#         i=0
#         multiplicator=0
#         for caracter in linie:
#             i+=1
#             while linie[i].isnumeric() and i<len(linie):
#                 multiplicator*=10+int(linie[i])
#                 i+=1

#     print(multiplicator)  
                
        


#                                       colocviu 2024
#sub1

# #a)

# def citire_numere():
#     with open("input.txt") as file:
#         matrice = [list(map(int, line.split())) for line in file if line.strip()]
#     return matrice


# #b)

# k=int(input())
# M=citire_numere()
# n=len(M[0])

# aparitii={}
# output=[]

# for j in range(n):
#     for i in M[j]:
#         if i not in aparitii:
#             aparitii[i]=1
#         else:
#             aparitii[i]+=1
    
# for i in aparitii:
#     if aparitii[i]>=k:
#         output.append(i)
# with open('output.txt', 'w') as outfile:
#     if output==[]:
#         print("Imposibil")
#     else:
#         output.sort(reverse=True)
#     for elemente in output:
#         outfile.write(str(elemente)+'\n')

# #c) si d)

# def insereaza_zerouri(lista, x):
#     lungime=len(lista[0])
#     for i in range(lungime):
#         nr_divizibil=0
#         output=[]
#         for j in lista[i]:
#             if j%(x+i)==0:
#                 nr_divizibil+=1
#                 output.append(j)
#                 output.append(0)
#             else:
#                 output.append(j)
#         if nr_divizibil==lungime:
#             output=[]
#         else:
#             #output.strip()
#             print(output)

# insereaza_zerouri(M, 2)


#sub2

#a)

# with open("input.txt") as file:
#     linii=file.readlines()
#     dict={}
#     muzica={}
#     for linie in linii:
#         linie.strip()
#         if linie.startswith("Gen"):
#             gen=linie[7:].strip()
#             if gen not in dict.keys():
#                 dict[gen]={}
#         else:
#             linie=linie.split(' / ')
#             nume=linie[0]
#             if nume not in dict[gen]:
#                 dict[gen][nume]=[]
#             artist=linie[1]
#             timp=linie[2].strip()
#             dict[gen][nume].append(artist)
#             dict[gen][nume].append(timp)

            
# #b)
# def playlist(lista, *args, durata_minima="02:00", durata_maxima="03:30"):
#     lista_finala=[]
#     for genuri in args:
#         for melodii in lista[genuri]:
#             if durata_minima<=lista[genuri][melodii][1] and lista[genuri][melodii][1]<=durata_maxima:
#                 lista_finala.append((genuri, melodii, lista[genuri][melodii][0], lista[genuri][melodii][1]))
#     lista_finala.sort(key=lambda x: (x[2], x[1]))
#     lista_finala.sort(key=lambda x:x[3], reverse=True)
#     for linie in lista_finala:
#         print(linie)
# playlist(dict, "Rock", "Hip-hop")


# #c)

# def adauga_melodie(lista, gen, titlu, artist, durata):
#     if gen not in lista.keys():
#         print("nu avem genu asta")
#     else:
#         lista[gen][titlu]=[]
#         lista[gen][titlu].append(artist)
#         lista[gen][titlu].append(durata)


# simulare tutoriat

# #1 a)
# def citire_matrice(nume_fisier):
#     with open(nume_fisier) as file:
#         matrice=[list(map(int, linie.split())) for linie in file if linie.strip()]
#     return matrice
            


# #b)

# def multimi(matrice, *args):
#     intersectie=[]
#     reuniune=[]
#     for indici in args:
#         linie_noua_neg=[]
#         for element in matrice[indici]:
#             if element<0: 
#                 linie_noua_neg.append(element)
#             else:
#                 if str(element)[:1]==str(element)[-1:]:
#                     reuniune.append(element)
#         intersectie.append(linie_noua_neg)

#     print(set().union(*reuniune))
#     return set.intersection(*map(set, intersectie))
    

    


# print(multimi(citire_matrice("input.txt"), 0,1,2,3))

#2

# def modifica_prefix(x, y, prop):
#     cuvinte_noi = [] 
#     contor = 0
#     for cuvant in prop.split():
#         if cuvant.startswith(x):
#             noul_cuvant = y + cuvant[len(x):]
#             cuvinte_noi.append(noul_cuvant)
#             contor += 1
#         else:
#             cuvinte_noi.append(cuvant)
#     prop_noua = " ".join(cuvinte_noi)
#     return prop_noua, contor


# def poz_max(lista):
#     maxim=max(lista)
#     indici=[i+1 for i,x in enumerate(lista) if x==maxim ]
#     print(*indici)  



# prefix=input()
# modificare=input()
# with open("input.txt") as file, open("output.txt", "w") as outfile:
#     prop=file.readlines()
#     lista_modif=[]
#     for propozitie in prop:
#         propozitie,indice=modifica_prefix(prefix, modificare, propozitie.strip())
#         lista_modif.append(indice)
#         outfile.write(propozitie+'\n')

# poz_max(lista_modif)


# with open("input.txt") as file:
#     linie=file.readline().split()
#     numar_autori=linie[0]
#     numar_carti=linie[1]
#     dict={}
#     for _ in range(int(numar_autori)):
#         autor=file.readline().split()
#         cod_autor=autor[0]
#         nume=autor[1]+" "+autor[2]
#         if cod_autor not in dict.keys():
#             dict[cod_autor]={
#                 "nume":nume,
#                 "carti":[]
#             }

#     for _ in range(int(numar_carti)):
#         linie=file.readline().split()
#         cod_autor=linie[0]
#         cod_carte=linie[1]
#         an=linie[2]
#         nr_pag=linie[3]
#         nume=' '.join(linie[4:])
#         informatii=[cod_carte, an, nr_pag, nume]
#         dict[cod_autor]["carti"].append(informatii)

# def sterge_carte(lista, cod_carte):
#     for autori in lista.keys():
#         for lista in dict[autori]["carti"]:
#             if cod_carte==int(lista[0]):
#                 dict[autori]["carti"].remove(lista)
#                 print(dict[autori]["nume"])




# from pprint import *
# cod=int(input())
# sterge_carte(dict,cod)
# pprint(dict)


# simulation

# import math 
#1
# with open("input.txt") as file, open("output.txt", "w") as outfile:
#     matrice=[list(map(int, linie.split())) for linie in file if linie.strip()]
#     lungime_linie=0
#     for linie in matrice:
#         for element in linie[:]:
#             rad=math.sqrt(element)
#             if rad.is_integer():
#                 print(element)
#                 linie.remove(element)
#         if len(linie)>lungime_linie:
#             lungime_linie=len(linie)


#     for linie in matrice:
#         while len(linie)<lungime_linie:
#             linie.append(-1)

#     for linii in matrice:
#         for elemente in linii:
#             outfile.write(str(elemente)+" ")
#         outfile.write("\n")


#2

# with open("input.txt") as file, open("output.txt", "w") as outfile:
#     elemente=file.readlines()
#     main=""
#     for compresie in elemente:
#         index=0
#         text_multiplu=""
#         multiplicator=0
#         reconstruct=""
#         while index<len(compresie):
#             if compresie[index]=='[':
#                 text_multiplu=""
#                 while compresie[index]!=']':
#                     text_multiplu+=compresie[index]
#                     index+=1
#             if compresie[index]==']':
#                 text_multiplu=text_multiplu[1:]
#                 multiplicator=compresie[index+1]
#                 reconstruct+=text_multiplu*int(multiplicator)
#                 index+=1
#             else:
#                 reconstruct+=compresie[index]
        
            

#             index+=1

#         main+=reconstruct
#         main+="; "
#     print(main.strip())
        
           

# subiect 1 a)


# def numere(*args):
#     informatii={}
#     for numere in args:
#         suma=0
#         aux=numere
#         while aux:
#             suma+=aux%10
#             aux//=10
#         medie=suma/len(str(numere))
#         if medie not in informatii.keys():
#             informatii[medie]=[numere]
#         else:
#             informatii[medie].append(numere)
#             informatii[medie].sort(reverse=True)
#     informatii=dict(sorted(informatii.items()))
#     print(informatii)

# numere(82375, 201, 51, 73, 3456, 2855, 1021, 90, 153)


#subiect 2 greedy

# m=int(input())
# n=int(input())
# matrice=[[float(input())for _ in range(n)] for _ in range(m)]
# suma=0
# afisare=[]
# for linii in matrice[::-1]:
#     if suma==0:
#         maxim=max([x for x in linii])
#         suma+=maxim
#         afisare.append(linii.index(maxim)+1)
#     else:
#         maxim=max([x for x in linii if x<maxim])
#         suma+=maxim
#         afisare.append(linii.index(maxim)+1)
# if suma==0:
#     print("imposibil")
# else:
#     print(suma)
#     for i,x in enumerate(afisare[::-1], start=1):
#         print(i,x)



g=int(input())
n=int(input())
k=int(input())

def bkt(g,n,k,suma_posibila=0,contor=0,lista_elemente=[]):
    for i in range(1, g+1):
        lista_elemente.append(i)
        contor+=1            
        for elemente in lista_elemente:
            suma_posibila+=elemente
        if suma_posibila>g:
            bkt()