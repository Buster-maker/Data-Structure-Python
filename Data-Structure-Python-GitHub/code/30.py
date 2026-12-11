def merge(a,b):
    i=j=0
    out=[]
    while i<len(a) and j<len(b):
        if a[i]<=b[j]:
            out.append(a[i])  # 取左侧较小值
            i+=1
        else:
            out.append(b[j])
            j+=1
    return out+a[i:]+b[j:]  # 接上剩余元素
def merge_sort(a):
    if len(a)<=1: return a  # 递归终止
    m=len(a)//2
    return merge(merge_sort(a[:m]),merge_sort(a[m:]))  # 分治合并
print(merge_sort([8,3,5,1]))
