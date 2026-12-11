graph = {'A':['B','C'], 'B':['A','D','E'], 'C':['A','F'], 'D':['B'], 'E':['B'], 'F':['C']}  # 无向图邻接表
def dfs(g,u,seen):
    seen.add(u)  # 标记访问
    print(u,end=' ')
    for v in g[u]:
        if v not in seen:
            dfs(g,v,seen)  # 深入未访问邻居
dfs(graph,'A',set())
