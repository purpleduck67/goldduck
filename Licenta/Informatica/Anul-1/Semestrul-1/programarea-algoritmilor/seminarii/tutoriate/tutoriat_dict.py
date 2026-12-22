#tutoriatu nuj care
# #2 a)
# dict={}
# with open("C:/faculta/pa/py/input.txt") as input_file:
#     for linie in input_file:
#         text=linie.strip().split(" % ")
#         cinema=text[0]
#         filme=text[1]
#         ore=text[2].split()
#         #print(cinema)
#         if cinema not in dict.keys():
#             dict[cinema]={}
#         if filme not in dict.keys():
#             dict[cinema][filme]=[]
#         dict[cinema][filme]=ore



# # for i,j in dict.items():
# #     print(i," ",j)

# #b)

# def sterge_ore(dict,cinema,film,ore):
#     for ora in ore:
#         if ora in dict[cinema][film]:
#             dict[cinema][film].remove(ora)
#     return dict[cinema]
# # cinema=input()
# # film=input()
# # ora=eval(input())
# # print(sterge_ore(dict,cinema,film,ora))
# #c)




# def cinema_film(dict,*ncinema,ora_min,ora_max):
#     sol=[]
#     for cinema in ncinema:
#         for film in dict[cinema]:
#             ok=True
#             for ora in dict[cinema][film]:
#                 if ora_min>ora or ora_max<ora:
#                     ok=False
#             if ok:
#                     tuplu=(film,cinema,dict[cinema][film]) 
#                     sol.append(tuplu)

#     sol.sort(key=lambda tuplu:(tuplu[0],-len(tuplu[2])))
#     return(sol)

# print(cinema_film(dict,'Cinema 1','Cinema 2',ora_min='14:00',ora_max='22:00'))



# #3 a)

# dict={}
# with open("C:/faculta/pa/py/input.txt") as input_file:
#     m,n=[int(aux) for aux in input_file.readline().split()]
#     autor={}
#     for _ in range(m):
#         key,nume,prenume=[aux for aux in input_file.readline().split()]
#         if key not in dict:
#             dict[key]={}
#         if nume not in dict:
#             dict[key][nume]={}
#         autor[key]=[nume,prenume]
    
#     for _ in range(n):
#         key, book_key,year,pages,title=[aux for aux in input_file.readline().strip().split(maxsplit=4)]
#         dict[key][book_key]=[year,pages,title]


#     def sterge_carte(dict,book):
#         for key,book_key in dict.items():
#              if book in book_key:
#                   del dict[key][book]

# sterge_carte(dict,"131")
# for i,j in dict.items():
#         print(i," ",j)


