from collections import deque
def shortest(g,start,end):
    q=deque([start])
    parent={start:None}  # 前驱也用于标记访问
    while q:
        u=q.popleft()
        if u==end:
            path=[]
            while u is not None:
                path.append(u)
                u=parent[u]  # 逆向恢复路径
            path.reverse()
            return len(path)-1,path
        for v in g[u]:
            if v not in parent:
                parent[v]=u  # 记录前驱
                q.append(v)
    return -1,[]
g={'A':['B','C'],'B':['A','D'],'C':['A','E'],'D':['B','F'],'E':['C','F'],'F':['D','E']}
print(shortest(g,'A','F'))
