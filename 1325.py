import sys
from collections import deque

input = sys.stdin.buffer.readline

N, M = map(int, input().split())

graph = [[] for _ in range(N + 1)]

for _ in range(M):
    parent, child = map(int, input().split())
    graph[child].append(parent)

length = [0] * (N + 1)

for root in range(1, N + 1):
    queue = deque([root])
    visited = [False] * (N + 1)
    visited[root] = True
    count = 1

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
                count += 1

    length[root] = count

ml = max(length)

sys.stdout.write(' '.join(
    str(root) for root in range(1, N + 1)
    if length[root] == ml
))