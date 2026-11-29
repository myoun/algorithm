N = int(input())
parents = [*map(int, input().split())]
del_node = int(input()) # 지울 노드

graph = [[] for _ in range(N)]

for child, parent in enumerate(parents):
    if parent == -1:
        root = child
    else:
        graph[parent].append(child)

def dfs(node):
    if node == del_node:
        return 0

    children = [
        child for child in graph[node] if child != del_node
    ]

    if not children:
        return 1

    return sum(dfs(child) for child in children)

print(dfs(root))