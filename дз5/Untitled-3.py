import random

def quick_sort_simple(arr):
    if len(arr) <= 1:
        return arr

    pivot = random.choice(arr)

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort_simple(left) + middle + quick_sort_simple(right)

nums = [64, 34, 25, 12, 22, 11, 90]
print(quick_sort_simple(nums))