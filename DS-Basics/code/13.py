def binary_search(arr, target):
    left = 0  # 左边界
    right = len(arr) - 1  # 右边界
    while left <= right:
        mid = (left + right) // 2  # 中间下标
        if arr[mid] == target:
            return mid  # 查找成功
        elif arr[mid] < target:
            left = mid + 1  # 向右查找
        else:
            right = mid - 1  # 向左查找
    return -1  # 未找到
arr = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(arr, 11))
