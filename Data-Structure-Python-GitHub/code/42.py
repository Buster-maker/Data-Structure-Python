def max_subarray(a):
    if not a: return 0  # 本例空数组返回0
    curr=best=a[0]
    for i in range(1,len(a)):
        x=a[i]  # 当前元素
        curr=max(x,curr+x)  # 重新开始或延续
        best=max(best,curr)  # 全局最优
    return best
print(max_subarray([-2,1,-3,4,-1,2,1,-5,4]))
