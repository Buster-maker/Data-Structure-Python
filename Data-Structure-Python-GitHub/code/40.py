import heapq
def kth(a,k):
    if not 1<=k<=len(a): return None
    h=[]  # 小根堆
    for x in a:
        heapq.heappush(h,x)  # 加入元素
        if len(h)>k: heapq.heappop(h)  # 淘汰最小值
    return h[0]  # 第K大
print(kth([3,2,1,5,6,4],2))
