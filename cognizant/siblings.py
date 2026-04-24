def identify_siblings(tree_array, x):
    tree_len = len(tree_array)
    level = 0
    start_index = level
    while start_index < tree_len:
        end_index = pow(2, level) + start_index
        if x in tree_array[start_index:end_index]:
            break
        level += 1
        start_index = (2 * start_index) + 1
    final_array = tree_array[start_index:end_index]
    final_array.remove(x)
    return final_array if final_array else [-1]

print(identify_siblings([1,2,3,4,5],5))