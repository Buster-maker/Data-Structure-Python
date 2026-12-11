def sift(a,n,i):
    while True:
        k=i
        l,r=2*i+1,2*i+2  # 左右孩子下标
        if l<n and a[l]>a[k]: k=l
        if r<n and a[r]>a[k]: k=r
        if k==i: break  # 堆性质满足
        a[i],a[k]=a[k],a[i]
        i=k  # 继续下沉
def heap_sort(a):
    n=len(a)
    for i in range(n//2-1,-1,-1): sift(a,n,i)  # 建堆
    for i in range(n-1,0,-1):
        a[0],a[i]=a[i],a[0]  # 最大值归位
        sift(a,i,0)  # 调整剩余堆
    return a
arr = [6, 3, 8, 2, 7, 1, 5]  # 待排序数组
print(heap_sort(arr))
