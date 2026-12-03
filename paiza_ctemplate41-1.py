N = int(input())
a, b = [], []
for i in range(N):
    x, y = map(int, input().split())
    a.append(x)
    b.append(y)
print(N + 1)
for i in range(N):
    print(a[i] + 1)
    print(b[i] + 1)