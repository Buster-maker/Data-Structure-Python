def insertion(a):
    for i in range(1,len(a)):
        x = a[i]  # 待插入元素
        j = i-1
        while j>=0 and a[j]>x:
            a[j+1] = a[j]  # 大元素后移
            j -= 1
        a[j+1] = x  # 插入
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(insertion(arr))
