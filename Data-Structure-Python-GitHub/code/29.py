def quick(a,l,r):
    if l>=r: return  # 递归终止
    i,j,pivot = l,r,a[l]  # 双指针及枢轴
    while i<j:
        while i<j and a[j]>=pivot: j -= 1  # 右找小值
        a[i] = a[j]
        while i<j and a[i]<=pivot: i += 1  # 左找大值
        a[j] = a[i]
    a[i] = pivot  # 枢轴归位
    quick(a,l,i-1)  # 排序左侧
    quick(a,i+1,r)  # 排序右侧
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
quick(arr,0,len(arr)-1)
print(arr)
