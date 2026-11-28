from collections import deque

N, M = map(int, input().split())

graph = [list(input()) for _ in range(M)] # 병사들의 옷 색 =  W or B

visited = set()
queue = deque([(0, 0)]) # 시작점 (0, 0)에서 BFS 시작

white = 0 # 아군
blue = 0 # 적군

tw, tb = 0, 0


for i in range(M):
    for j in range(N):
        if (i, j) not in visited:
            queue.append((i, j))
            tw, tb = 0, 0

        while queue:
            node = queue.popleft()

            if node not in visited:
                visited.add(node)
                color = graph[node[0]][node[1]]

                if color == 'W':
                    tw += 1
                else:
                    tb += 1

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nx, ny = node[0] + dx, node[1] + dy

                    if 0 <= nx < M and 0 <= ny < N and (nx, ny) not in visited:
                        if graph[nx][ny] == color:
                            queue.append((nx, ny))

        white += tw ** 2
        blue += tb ** 2
        tw, tb = 0, 0

print(white, blue)