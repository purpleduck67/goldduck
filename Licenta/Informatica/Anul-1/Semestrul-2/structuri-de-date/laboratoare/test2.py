import random
import time
import sys
import matplotlib.pyplot as plt

class recursionlimit:
    def __init__(self, limit):
        self.limit = limit

    def __enter__(self):
        self.old_limit = sys.getrecursionlimit()
        sys.setrecursionlimit(self.limit)

    def __exit__(self, type, value, tb):
        sys.setrecursionlimit(self.old_limit)

def generate_edge_cases(size):
    return {
        "Random": [random.randint(1, 100000) for _ in range(size)],
        "Sorted (Ascending)": list(range(size)),
        "Reversed (Descending)": list(range(size, 0, -1)),
        "Constant (All Same)": [42] * size
    }

def bubble_sort(vector):
    length = len(vector)
    for i in range(length):
        for j in range(0, length-i-1):
            if vector[j] > vector[j+1]:
                vector[j], vector[j+1] = vector[j+1], vector[j]
    return vector

def merge(left_arr, right_arr):
    left_i = right_i = 0
    sorted_arr = []    
    while left_i < len(left_arr) and right_i < len(right_arr):
        if left_arr[left_i] < right_arr[right_i]:
            sorted_arr.append(left_arr[left_i])
            left_i += 1
        else:
            sorted_arr.append(right_arr[right_i])
            right_i += 1
    sorted_arr.extend(left_arr[left_i:])
    sorted_arr.extend(right_arr[right_i:])
    return sorted_arr
    
def merge_sort(vector):
    if len(vector) <= 1:
        return vector
    mid = len(vector) // 2
    left_arr = vector[:mid]
    right_arr = vector[mid:]
    left_sort = merge_sort(left_arr)
    right_sort = merge_sort(right_arr)
    return merge(left_sort, right_sort)

def heapify(vector, length, index):
    maxim = index
    left = 2 * index + 1
    right = 2 * index + 2
    if left < length and vector[maxim] < vector[left]:
        maxim = left
    if right < length and vector[maxim] < vector[right]:
        maxim = right
    if maxim != index:
        vector[index], vector[maxim] = vector[maxim], vector[index]
        heapify(vector, length, maxim)

def heap_sort(vector):
    for i in range(len(vector)//2 - 1, -1, -1):
        heapify(vector, len(vector), i)
    for i in range(len(vector)-1, 0, -1):
        vector[i], vector[0] = vector[0], vector[i]
        heapify(vector, i, 0)

def radix_sort(vector):
    if not vector: return vector
    maxim = max(vector)
    exp = 1
    while maxim // exp > 0:
        buckets = [[] for _ in range(10)]
        for value in vector:
            digit = (value // exp) % 10
            buckets[digit].append(value)
        vector.clear()
        for bucket in buckets:
            vector.extend(bucket)
        exp *= 10
    return vector          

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


def benchmark_algorithm(func, original_vector, is_quick_sort=False, runs=10):
    total_time = 0
    for _ in range(runs):
        test_vector = original_vector.copy() 
        start_time = time.perf_counter()
        
        if is_quick_sort:
            with recursionlimit(100000):
                func(test_vector, 0, len(test_vector)-1)
        else:
            func(test_vector)
            
        end_time = time.perf_counter()
        total_time += (end_time - start_time)
        
    return total_time / runs


if __name__ == "__main__":
    SIZES = [10, 100, 1000, 10000] 
    RUNS = 10
    
    algorithms = [
        ("Bubble Sort", bubble_sort, False),
        ("Merge Sort", merge_sort, False),
        ("Heap Sort", heap_sort, False),
        ("Radix Sort", radix_sort, False),
        ("QS (Last Pivot)", quick_sort_last, True),
        ("QS (Random Pivot)", quick_sort_random, True),
        ("QS (Median Pivot)", quick_sort_median, True) 
    ]
    
    results = {
        "Random": {alg[0]: [] for alg in algorithms},
        "Sorted (Ascending)": {alg[0]: [] for alg in algorithms},
        "Reversed (Descending)": {alg[0]: [] for alg in algorithms},
        "Constant (All Same)": {alg[0]: [] for alg in algorithms}
    }

    print("Starting Benchmarks...\n")
    for size in SIZES:
        print(f"Testing Array Size: {size}")
        datasets = generate_edge_cases(size)
        
        for data_name, data_vector in datasets.items():
            for alg_name, alg_func, is_qs in algorithms:
                avg_time = benchmark_algorithm(alg_func, data_vector, is_qs, RUNS)
                results[data_name][alg_name].append(avg_time)
                
    print("\nBenchmarking Complete. Generating Graphs...")

    fig, axs = plt.subplots(2, 2, figsize=(16, 10))
    fig.suptitle('Sorting Algorithm Performance Across Edge Cases', fontsize=16, fontweight='bold')
    axs = axs.flatten()
    edge_case_names = list(results.keys())
    
    style_map = {
        "Bubble Sort": ('red', 'o'),
        "Merge Sort": ('blue', 's'),
        "Heap Sort": ('green', 'd'),
        "Radix Sort": ('purple', 'x'),
        "QS (Last Pivot)": ('orange', '^'),
        "QS (Random Pivot)": ('cyan', 'v'),
        "QS (Median Pivot)": ('black', '*')
    }
    
    for i in range(4):
        case_name = edge_case_names[i]
        ax = axs[i]
        
        for alg_name in results[case_name]:
            color, marker = style_map[alg_name]
            ax.plot(SIZES, results[case_name][alg_name], label=alg_name, 
                    color=color, marker=marker, linewidth=2, markersize=6)
            
        ax.set_title(case_name)
        ax.set_xlabel('Array Size (Elements)')
        ax.set_ylabel('Time (Seconds)')
        ax.set_xscale('log')
        ax.set_yscale('log')
        ax.grid(True, which="both", ls="--", alpha=0.5)
        ax.legend()

    plt.tight_layout()
    plt.show()