def boundary(a,x,first):
    l,r=0,len(a)-1
    ans=-1
    while l<=r:
        m=(l+r)//2
        if a[m]==x:
            ans=m  # 保存命中位置
            if first: r=m-1  # 向左找首位置
            else: l=m+1  # 向右找末位置
        elif a[m]<x: l=m+1
        else: r=m-1
    return ans
a=[1,2,2,2,3,4]
print(boundary(a,2,True),boundary(a,2,False))
