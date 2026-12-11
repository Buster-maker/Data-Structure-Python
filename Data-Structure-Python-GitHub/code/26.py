def selection(a):
    for i in range(len(a)-1):
        k = i  # 最小元素下标
        for j in range(i+1,len(a)):
            if a[j]<a[k]: k = j  # 更新最小值
        a[i],a[k] = a[k],a[i]  # 交换
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(selection(arr))
