INF = float('inf')  # 无边
graph = [[0,4,1,INF],[4,0,2,1],[1,2,0,5],[INF,1,5,0]]  # 带权邻接矩阵
def floyd(g):
    d = [row[:] for row in g]  # 复制矩阵
    n = len(d)
    for k in range(n):  # 中间点必须在外层
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j],d[i][k]+d[k][j])  # 松弛
    return d
for row in floyd(graph): print(row)
