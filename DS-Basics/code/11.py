from collections import deque
def dfs(graph, node, visited):
    visited.add(node)  # 标记已访问
    print(node, end=" ")
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)  # 递归深入
def bfs(graph, start):
    queue = deque([start])  # 起点入队
    visited = {start}  # 标记起点
    while queue:
        node = queue.popleft()  # 出队
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)  # 防止重复
                queue.append(neighbor)  # 邻居入队
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B"],
    "F": ["C"]
}
print("DFS：")
dfs(graph, "A", set())
print("\nBFS：")
bfs(graph, "A")
