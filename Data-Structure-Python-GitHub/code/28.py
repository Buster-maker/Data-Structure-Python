def shell(a):
    gap = len(a)//2  # 初始增量
    while gap:
        for i in range(gap,len(a)):
            x,j = a[i],i
            while j>=gap and a[j-gap]>x:
                a[j] = a[j-gap]  # 同组元素后移
                j -= gap
            a[j] = x
        gap //= 2  # 缩小增量
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(shell(arr))
