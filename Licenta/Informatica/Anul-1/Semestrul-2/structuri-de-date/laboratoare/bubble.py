import random
import time
import sys

#https://stackoverflow.com/questions/3323001/what-is-the-maximum-recursion-depth-and-how-to-increase-it
class recursionlimit:
    def __init__(self, limit):
        self.limit = limit

    def __enter__(self):
        self.old_limit = sys.getrecursionlimit()
        sys.setrecursionlimit(self.limit)

    def __exit__(self, type, value, tb):
        sys.setrecursionlimit(self.old_limit)


#generate
def generate_test_vectors(filename="vectors.txt"):
    sizes = [10, 100, 1000, 10000,50000] 
    with open(filename, 'w') as f:
        for size in sizes:
            vector = [random.randint(1, 100000) for _ in range(size)]
            f.write(f'lungime: {size}' + '\n')
            f.write(",".join(map(str, vector)) + "\n\n")



#algs
#1
def bubble_sort(vector):
    length=len(vector)
    for i in range(length):
        for j in range(0, length-i-1):
            if vector[j] > vector[j+1]:
                vector[j], vector[j+1] = vector[j+1],vector[j]
    return vector


#2
def merge(left_arr, right_arr):

    left_i=right_i=0
    sorted=[]    
    while left_i<len(left_arr) and right_i<len(right_arr):
        if left_arr[left_i]<right_arr[right_i]:
            sorted.append(left_arr[left_i])
            left_i+=1
        else:
            sorted.append(right_arr[right_i])
            right_i+=1
        
    sorted.extend(left_arr[left_i:])
    sorted.extend(right_arr[right_i:])

    return sorted
    

def merge_sort(vector):
    if len(vector)<=1:
        return vector

    mid=len(vector)//2

    left_arr=vector[:mid]
    right_arr=vector[mid:]

    left_sort=merge_sort(left_arr)
    right_sort=merge_sort(right_arr)
    return merge(left_sort,right_sort)
    
#3
def partition(vector, low ,high):
    i=low-1
    pivot=vector[high]
    for j in range(low,high):
        if vector[j]<pivot:
            i+=1
            vector[i],vector[j]=vector[j],vector[i]
    vector[i+1],vector[high]=vector[high],vector[i+1]
    return i+1

def quick_sort(vector,low,high):
    if low<high:
        pivot_i=partition(vector,low,high)
        quick_sort(vector,low,pivot_i-1)
        quick_sort(vector,pivot_i+1,high)


#4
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


def heap_sort(vector):

    for i in range(len(vector)//2-1,-1,-1):
        heapify(vector,len(vector),i)
    
    for i in range(len(vector)-1,0,-1):
        vector[i],vector[0]=vector[0],vector[i]
        heapify(vector,i,0)

#5

def radix_sort(vector):
    radix_vector=[]
    maxim=max(vector)
    exp=1

    while maxim//exp>0:
        radix_vector = [[] for _ in range(10)]
        for value in vector:
            
            radix_index=(value//exp)%10
            radix_vector[radix_index].append(value)
        vector.clear()
        for value in radix_vector:
            vector.extend(value)
        exp*=10


    return vector          



#testing
def testing_bubble(vector):
    start_time=time.perf_counter()
    bubble_sort(vector)
    end_time=time.perf_counter()
    return end_time-start_time

def testing_merge(vector):
    start_time=time.perf_counter()
    merge_sort(vector)
    end_time=time.perf_counter()
    return end_time-start_time

def testing_quick(vector,low,high):
    start_time=time.perf_counter()
    quick_sort(vector,low,high)
    end_time=time.perf_counter()
    return end_time-start_time

def testing_heap(vector):
    start_time=time.perf_counter()
    heap_sort(vector)
    end_time=time.perf_counter()
    return end_time-start_time

def testing_radix(vector):
    start_time=time.perf_counter()
    radix_sort(vector)
    end_time=time.perf_counter()
    return end_time-start_time


def testing():
    print("testing algorithms...")



generate_test_vectors()
with open("vectors.txt", "r") as file:
    lines=file.readlines()
    for line in lines:
        if line.startswith("lungime"):
            print(line.strip())
        elif line != '\n':
            vector= [int(x) for x in line.split(',')]
            
            print(f'bubble: {testing_bubble(vector.copy())} s\n')
            print(f'merge:  {testing_merge(vector.copy())} s\n')
            with recursionlimit(100000):
                print(f'quick:  {testing_quick(vector.copy(),0,len(vector.copy())-1)} s\n')
            print(f'heap:   {testing_heap(vector.copy())} s\n')
            print(f'radix:  {testing_radix(vector.copy())} s\n')


