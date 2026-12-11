def knapsack(weights,values,C):
    dp=[0]*(C+1)  # 各容量最优价值
    for w,v in zip(weights,values):
        for j in range(C,w-1,-1):  # 倒序遍历容量
            dp[j]=max(dp[j],dp[j-w]+v)  # 不选或选择
    return dp[C]
print(knapsack([1,3,4],[15,20,30],4))
