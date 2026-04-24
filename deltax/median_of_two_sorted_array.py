def median(arr1,arr2):
    merged=arr1+arr2
    merged.sort()
    median=merged[len(merged)//2]
    return median
print(median([-5, 3, 6, 12, 15],[-12, -10, -6, -3, 4, 10]))