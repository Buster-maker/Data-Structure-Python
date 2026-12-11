def bubble(a):
    for i in range(len(a)-1):
        changed = False  # 记录是否交换
        for j in range(len(a)-1-i):
            if a[j]>a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]  # 交换相邻逆序元素
                changed = True
        if not changed: break  # 已有序
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(bubble(arr))
