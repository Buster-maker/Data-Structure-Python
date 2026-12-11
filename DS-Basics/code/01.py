def insert(arr, index, value):
    if index < 0 or index > len(arr):
        return False  # 非法下标
    arr.append(None)  # 扩展空间
    for i in range(len(arr)-1, index, -1):
        arr[i] = arr[i-1]  # 向右移动
    arr[index] = value  # 插入
    return True
def delete(arr, index):
    if index < 0 or index >= len(arr):
        return False  # 非法下标
    for i in range(index, len(arr)-1):
        arr[i] = arr[i+1]  # 向左移动
    arr.pop()  # 删除多余元素
    return True
def search(arr, value):
    for i in range(len(arr)):
        if arr[i] == value:
            return i  # 返回下标
    return -1  # 未找到
arr = [10, 20, 30, 40, 50]
insert(arr, 2, 25)
print("插入后：", arr)
delete(arr, 3)
print("删除后：", arr)
print("40的位置：", search(arr, 40))
