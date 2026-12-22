import matplotlib.pyplot as plt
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
    sizes = [10, 100, 1000, 10000, 25000] 
    print("""
    Alege ce tip de vectori sa se genereze pentru test:
      1. vector random
      2. vector sortat ascended
      3. vector sortat descended
      4. vector constant
""")
    input_data=input()
    with open(filename, 'w') as f:
        match int(input_data):
            case 1:
                for size in sizes:
                    vector = [random.randint(1, 100000) for _ in range(size)]
                    f.write(f'lungime: {size}' + '\n')
                    f.write(",".join(map(str, vector)) + "\n\n")
            case 2:
                for size in sizes:
                    vector_sorted=list(range(size))
                    f.write(f'lungime sortat: {size}' + '\n')
                    f.write(",".join(map(str, vector_sorted)) + "\n\n")
            case 3:
                for size in sizes:
                    vector_desorted=list(range(size, 0, -1))
                    f.write(f'lungime sortat invers: {size}' + '\n')
                    f.write(",".join(map(str, vector_desorted)) + "\n\n")
            case 4:
                for size in sizes:
                    constant=[50]*size
                    f.write(f'lungime - constant: {size}' + '\n')
                    f.write(",".join(map(str, constant)) + "\n\n")
            case 5:
                print('invalid option')

            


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

def partition_last(vector, low, high):
    i = low - 1
    pivot = vector[high]
    for j in range(low, high):
        if vector[j] < pivot:
            i += 1
            vector[i], vector[j] = vector[j], vector[i]
    vector[i+1], vector[high] = vector[high], vector[i+1]
    return i + 1

def quick_sort_last(vector, low, high):
    if low < high:
        pivot_i = partition_last(vector, low, high)
        quick_sort_last(vector, low, pivot_i - 1)
        quick_sort_last(vector, pivot_i + 1, high)

def partition_random(vector, low, high):
    rand_idx = random.randint(low, high)
    vector[high], vector[rand_idx] = vector[rand_idx], vector[high]
    i = low - 1
    pivot = vector[high]
    for j in range(low, high):
        if vector[j] < pivot:
            i += 1
            vector[i], vector[j] = vector[j], vector[i]
    vector[i+1], vector[high] = vector[high], vector[i+1]
    return i + 1

def quick_sort_random(vector, low, high):
    if low < high:
        pivot_i = partition_random(vector, low, high)
        quick_sort_random(vector, low, pivot_i - 1)
        quick_sort_random(vector, pivot_i + 1, high)

def partition_median(vector, low, high):
    mid = (low + high) // 2
    
    if vector[low] > vector[mid]:
        vector[low], vector[mid] = vector[mid], vector[low]
    if vector[mid] > vector[high]:
        vector[mid], vector[high] = vector[high], vector[mid]
    if vector[low] > vector[mid]:
        vector[low], vector[mid] = vector[mid], vector[low]
    vector[mid], vector[high] = vector[high], vector[mid]
    
    i = low - 1
    pivot = vector[high]
    for j in range(low, high):
        if vector[j] < pivot:
            i += 1
            vector[i], vector[j] = vector[j], vector[i]
    vector[i+1], vector[high] = vector[high], vector[i+1]
    return i + 1

def quick_sort_median(vector, low, high):
    if low < high:
        pivot_i = partition_median(vector, low, high)
        quick_sort_median(vector, low, pivot_i - 1)
        quick_sort_median(vector, pivot_i + 1, high)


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


#hibrid

def hibrid(vector):
    if len(vector)>100:
        first_part=vector[:100]
        last_part=vector[100:]
        quick_sort_median(first_part,0,len(first_part)-1)
        radix_sort(last_part)
    else:
        quick_sort_median(vector,0,len(vector)-1)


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

def testing_quick_last(vector,low,high):
    start_time=time.perf_counter()
    quick_sort_last(vector,low,high)
    end_time=time.perf_counter()
    return end_time-start_time

def testing_quick_random(vector,low,high):
    start_time=time.perf_counter()
    quick_sort_random(vector,low,high)
    end_time=time.perf_counter()
    return end_time-start_time

def testing_quick_median(vector,low,high):
    start_time=time.perf_counter()
    quick_sort_median(vector,low,high)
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


def testing_hibrid(vector):
    start_time=time.perf_counter()
    hibrid(vector)
    end_time=time.perf_counter()
    return end_time-start_time

generate_test_vectors()

sizes_plotted = []
bubble_times = []
merge_times = []
quick_times_last = []
quick_times_random = []
quick_times_median = []
heap_times = []
radix_times = []
hibrid_times=[]

with open("vectors.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        if line.startswith("lungime"):
            size = int(line.split(":")[1].strip())
            sizes_plotted.append(size)
            print(f"\nTesting size: {size}")
            
        elif line != '\n':
            vector = [int(x) for x in line.split(',')]
            b_time = testing_bubble(vector.copy())
            bubble_times.append(b_time)
            
            m_time = testing_merge(vector.copy())
            merge_times.append(m_time)
            
            with recursionlimit(100000):
                q_time = testing_quick_last(vector.copy(), 0, len(vector)-1)
            quick_times_last.append(q_time)
            with recursionlimit(100000):
                q_time = testing_quick_random(vector.copy(), 0, len(vector)-1)
            quick_times_random.append(q_time)
            with recursionlimit(100000):
                q_time = testing_quick_median(vector.copy(), 0, len(vector)-1)
            quick_times_median.append(q_time)
            
            h_time = testing_heap(vector.copy())
            heap_times.append(h_time)
            
            r_time = testing_radix(vector.copy())
            radix_times.append(r_time)

            hib_times=testing_hibrid(vector.copy())
            hibrid_times.append(hib_times)
            

plt.figure(figsize=(10, 6))
plt.plot(sizes_plotted, bubble_times, label='Bubble Sort', marker='o')
plt.plot(sizes_plotted, merge_times, label='Merge Sort', marker='s')
plt.plot(sizes_plotted, quick_times_last, label='Quick Sort Last Pivot', marker='v')
plt.plot(sizes_plotted, quick_times_random, label='Quick Sort Random Pivot', marker='>')
plt.plot(sizes_plotted, quick_times_median, label='Quick Sort Median Pivot', marker='^')
plt.plot(sizes_plotted, heap_times, label='Heap Sort', marker='d')
plt.plot(sizes_plotted, radix_times, label='Radix Sort', marker='x')
plt.plot(sizes_plotted, hibrid_times, label='Hibrid', marker='8')
plt.title('Sorting Algorithm Performance')
plt.xlabel('Number of Elements')
plt.ylabel('Time (Seconds)')
plt.xscale('log') 
plt.yscale('log')
plt.grid(True, which="both", ls="--", alpha=0.5)
plt.legend() 
plt.show()


print(f'bubble sort: {bubble_times}')
print(f'merge sort: {merge_times}')
print(f'QS last sort: {quick_times_last}')
print(f'QS random sort: {quick_times_random}')
print(f'QS median sort: {quick_times_median}')
print(f'heap sort: {heap_times}')
print(f'radix sort: {radix_times}')
print(f'hibrid sort: {hibrid_times}')