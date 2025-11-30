# linear_search.py
def linear_search(arr, target):
    index = -1
    found = False
    i = 0
    n = len(arr)
    while i < n and not found:  # 循环条件：索引在范围内 且 未找到目标
        if arr[i] == target:    # 内部路径：找到目标
            found = True
            index = i
        i += 1                  # 循环变量递增
    return index