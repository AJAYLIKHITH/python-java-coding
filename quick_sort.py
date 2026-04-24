def quick_sort(arr, low, high):
    if low < high:
        partition_index = partition(arr, low, high)
        quick_sort(arr, low, partition_index - 1)
        quick_sort(arr, partition_index + 1, high)
    return arr

def partition(arr, low, high):
    pivot = arr[low]
    i = low 
    j = high

    while True:
        while arr[i] <= pivot and i<j:
            i += 1
        while arr[j] > pivot:
            j -= 1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    arr[low], arr[j] = arr[j], arr[low]
    return j

# Driver code
arr = [38, 90, 47, 69, 52, 88, 71, 18, 20]
low = 0
high = len(arr) - 1
print(quick_sort(arr, low, high))
