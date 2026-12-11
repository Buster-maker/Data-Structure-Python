INF = float('inf')  # 无边
graph = [[0,4,1,INF],[4,0,2,1],[1,2,0,5],[INF,1,5,0]]  # 带权邻接矩阵
def prim(g):
    n = len(g)
    if not n: return 0
    d = [float('inf')]*n  # 到树的最小边权
    seen = [False]*n
    d[0] = 0
    total = 0
    for _ in range(n):
        u = -1
        for v in range(n):
            if not seen[v] and (u == -1 or d[v]<d[u]): u = v
        if u == -1 or d[u] == float('inf'): return None  # 不连通
        seen[u] = True
        total += d[u]  # 累加边权
        for v in range(n):
            if not seen[v]: d[v] = min(d[v],g[u][v])  # 更新边权
    return total
print(prim(graph))
