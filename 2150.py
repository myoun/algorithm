import sys

sys.setrecursionlimit(20_000)
input = sys.stdin.readline

V, E = map(int, input().split())

graph = [[] for _ in range(V)]
reverse = [[] for _ in range(V)]

for _ in range(E):
    a, b = map(int, input().split())
    graph[a-1].append(b-1)
    reverse[b-1].append(a-1)

# 1. dfs
# 2. 뒤집기
# 3. dfs

visited = [False] * V
stack = []

def dfs(node):
    visited[node] = True

    for nxt in graph[node]:
        if not visited[nxt]:
            dfs(nxt)

    stack.append(node)

for i in range(V):
    if not visited[i]:
        dfs(i)

visited = [False] * V
scc = []

def reverse_dfs(node, component):
    visited[node] = True
    component.append(node+1)

    for nxt in reverse[node]:
        if not visited[nxt]:
            reverse_dfs(nxt, component)

while stack:
    node = stack.pop()

    if not visited[node]:
        component = []
        reverse_dfs(node, component)
        scc.append(component)

scc = sorted(map(sorted, scc))

print(len(scc))

for i in range(len(scc)):
    print(*scc[i], -1)