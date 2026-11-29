from collections import deque

N, M = map(int, input().split())

graph = [[] for _ in range(N)]

for i in range(M):
    a, b = map(int, input().split())
    graph[a-1].append(b-1)
    graph[b-1].append(a-1)

visited = [False] * N

def bfs(root):
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if visited[node]:
            continue

        visited[node] = True

        for nxt in graph[node]:
            if not visited[nxt]:
                queue.append(nxt)

count = 0

for i in range(N):
    if not visited[i]:
        bfs(i)
        count += 1

print(count)