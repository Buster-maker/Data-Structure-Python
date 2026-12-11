from collections import deque
def topo(g):
    indeg = {u:0 for u in g}  # 初始入度
    for u in g:
        for v in g[u]: indeg[v] += 1  # 统计入度
    q = deque(u for u in g if indeg[u]==0)
    out = []
    while q:
        u = q.popleft()
        out.append(u)
        for v in g[u]:
            indeg[v] -= 1  # 删除对应边
            if indeg[v]==0: q.append(v)
    return out if len(out)==len(g) else None  # 有环则失败
graph = {'A':['B','C'],'B':['D'],'C':['D'],'D':['E'],'E':[]}
print(topo(graph))
