def rem_11(num):
    if num<11:
        return num
    de=num//11
    ext=de*11
    return num-ext
print(rem_11(121))    