A, B = map(int, input().split())

# 가장 생각없이 푸는 방법

prefix = [0]

for i in range(A, B+1):
    b = bin(i)
    cc = 0
    for c in b:
        if c == '1':
            cc += 1
    prefix.append(prefix[-1]+cc)


print(prefix)