def binary(a,x):
    l,r=0,len(a)-1  # 闭区间
    while l<=r:
        m=(l+r)//2  # 中点
        if a[m]==x: return m
        if a[m]<x: l=m+1  # 搜索右半部分
        else: r=m-1  # 搜索左半部分
    return -1  # 未找到
print(binary([1,3,5,7,9,11,13],9))
