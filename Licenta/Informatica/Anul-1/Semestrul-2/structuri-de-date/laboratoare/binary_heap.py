#la fel ca la tema1
def heapify(vector,length,index):
    maxim=index
    left=2*index+1
    right=2*index+2

    if left<length and vector[maxim] < vector[left]:
        maxim=left
    if right<length and vector[maxim] < vector[right]:
        maxim=right

    if maxim !=index:
        vector[index],vector[maxim]=vector[maxim],vector[index]
        heapify(vector,length,maxim)


def insert(vector, newNum):
    vector.append(newNum)
    current = len(vector) - 1
    while current > 0:
        parent = (current - 1) // 2
        if vector[current] > vector[parent]:
            vector[current], vector[parent] = vector[parent], vector[current]
            current = parent
        else:
            break


def search(vector, num):
    for i, val in enumerate(vector):
        if val == num:
            return i
    return -1


def deleteNode(vector, num):
    size = len(vector)
    i = search(vector, num)
    if  i == -1:
        return False
    
    vector[i], vector[size-1] = vector[size-1], vector[i]
    vector.pop() 
    if i < len(vector):
        heapify(vector, len(vector), i)

#tests

my_heap = []
values_to_insert = [3, 9, 2, 1, 4, 5]
for val in values_to_insert:
    insert(my_heap, val)
print(f"Heap after inserts: {my_heap}") 

target = 4
index = search(my_heap, target)
print(f"Value {target} found at index: {index}")

deleteNode(my_heap, target)
print(f"Heap after deleting {target}: {my_heap}")

root_val = my_heap[0]
deleteNode(my_heap, root_val)
print(f"Heap after deleting root: {my_heap}")

result = deleteNode(my_heap, 999)
print(f"deleting 999. {result}")