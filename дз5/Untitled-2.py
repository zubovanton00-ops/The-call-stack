def find_max(arr, low, high):
    if low == high:
        return arr[low]

    mid = (low + high) // 2

    max_left = find_max(arr, low, mid)
    max_right = find_max(arr, mid + 1, high)

    return max(max_left, max_right)


def get_max(arr):
    if not arr:
        return None  
    return find_max(arr, 0, len(arr) - 1)


nums = [3, 7, 2, 9, 4, 1, 8]
print(get_max(nums))