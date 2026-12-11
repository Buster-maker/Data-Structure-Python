def components(g):
    seen = set()
    def dfs(u):
        seen.add(u)  # 标记当前顶点
        for v in g[u]:
            if v not in seen: dfs(v)
    count = 0
    for u in g:
        if u not in seen:
            dfs(u)  # 访问一个完整分量
            count += 1
    return count
graph = {'A':['B'],'B':['A','C'],'C':['B'],'D':['E'],'E':['D'],'F':[]}
print(components(graph))
