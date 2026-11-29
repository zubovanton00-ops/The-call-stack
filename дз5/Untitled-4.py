import random
import time

def partition(arr, low, high):
    pivot_idx = random.randint(low, high)
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

def insertion_sort(arr):
    a = arr[:]  
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def measure(func, data, iterations=3):
    times = []
    for _ in range(iterations):
        d = data[:]
        t0 = time.perf_counter()
        func(d)
        times.append(time.perf_counter() - t0)
    return sum(times) / iterations

sizes = [10, 100, 1000, 10000]
print(f"{'n':<8} {'QS, мс':<12} {'IS, мс':<12} {'IS медленнее в':<15}")
print("-" * 50)
for n in sizes:
    data = [random.randint(0, 1000) for _ in range(n)]
    t_qs = measure(quick_sort, data)
    t_is = measure(insertion_sort, data)
    ratio = t_is / t_qs if t_qs > 0 else float('inf')
    print(f"{n:<8} {t_qs*1000:<12.4f} {t_is*1000:<12.4f} {ratio:<15.1f}x")