def inverse_count(arr):
    inv_ct=0
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]>arr[j]:
                inv_ct+=1
    return inv_ct
print(inverse_count([5,4,1,2,6,7]))