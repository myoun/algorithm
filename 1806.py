N, S = map(int, input().split())

A = [*map(int, input().split())]

prefix = [0] * (N+1)

prefix[1] = A[0]

for i in range(2, N+1):
    v = A[i-1]
    prefix[i] = prefix[i-1]+v

start, end = 1, 1
minimum = 999999

while end <= N:
    part_sum = prefix[end] - prefix[start-1]
    if part_sum >= S:
        minimum = min(end-start+1, minimum)
        start += 1
    else:
        end += 1


if minimum > 100000:
    print(0)
else:
    print(minimum)
    