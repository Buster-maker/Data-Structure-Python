def bubble_sort(arr):
    n = len(arr)  # 数组长度
    for i in range(n-1):
        swapped = False  # 交换标记
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]  # 交换
                swapped = True
        if not swapped:
            break  # 已有序
    return arr
arr = [5, 3, 8, 2, 1]
print("排序前：", arr)
print("排序后：", bubble_sort(arr))
