graph = {'A':['B','C'], 'B':['A','D','E'], 'C':['A','F'], 'D':['B'], 'E':['B'], 'F':['C']}  # 无向图邻接表
from collections import deque
def bfs(g,start):
    q = deque([start])  # 起点入队
    seen = {start}
    while q:
        u = q.popleft()  # 队首出队
        print(u,end=' ')
        for v in g[u]:
            if v not in seen:
                seen.add(v)  # 入队时标记
                q.append(v)
bfs(graph,'A')
