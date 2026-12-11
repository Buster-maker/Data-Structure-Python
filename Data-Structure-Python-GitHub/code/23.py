def kruskal(n,edges):
    parent = list(range(n))  # 每个顶点初始独立
    size = [1]*n
    def find(x):
        if parent[x] != x: parent[x] = find(parent[x])  # 路径压缩
        return parent[x]
    total = 0
    chosen = []
    for u,v,w in sorted(edges,key=lambda e:e[2]):  # 按边权排序
        a,b = find(u),find(v)
        if a != b:
            if size[a]<size[b]: a,b = b,a
            parent[b] = a  # 按大小合并
            size[a] += size[b]
            total += w
            chosen.append((u,v,w))
    return (chosen,total) if len(chosen)==max(0,n-1) else None
edges = [(0,1,4),(0,2,1),(1,2,2),(1,3,1),(2,3,5)]
print(kruskal(4,edges))
