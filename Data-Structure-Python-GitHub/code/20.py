INF = float('inf')  # 无边
graph = [[0,4,1,INF],[4,0,2,1],[1,2,0,5],[INF,1,5,0]]  # 带权邻接矩阵
def dijkstra(g,start):
    n = len(g)
    dist = [float('inf')]*n  # 暂定距离
    seen = [False]*n
    dist[start] = 0
    for _ in range(n):
        u = -1
        for v in range(n):
            if not seen[v] and (u == -1 or dist[v]<dist[u]):
                u = v  # 选择距离最小顶点
        if u == -1 or dist[u] == float('inf'): break  # 不可达
        seen[u] = True
        for v in range(n):
            if not seen[v]:
                dist[v] = min(dist[v],dist[u]+g[u][v])  # 松弛
    return dist
print(dijkstra(graph,0))
