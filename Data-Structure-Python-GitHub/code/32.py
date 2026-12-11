def radix(a):
    if not a: return a
    exp=1  # 当前位权
    m=max(a)
    while m//exp>0:
        buckets=[[] for _ in range(10)]  # 十个桶
        for x in a: buckets[x//exp%10].append(x)  # 稳定分桶
        a=[x for b in buckets for x in b]  # 顺序收集
        exp*=10  # 处理下一位
    return a
print(radix([170,45,75,90,802,24,2,66]))
