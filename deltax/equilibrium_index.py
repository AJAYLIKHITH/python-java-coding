def equilibrium(arr):
    for i in range(len(arr)):
        if sum(arr[:i])==sum(arr[i+1:]):
            return i
    return -1
print(equilibrium([-7, 1, 5, 2, -4, 3, 0]))