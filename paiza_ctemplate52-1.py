N = int(input())
M = int(input())
a, b, c = [], [], []
for i in range(N):
    x, y, z = map(int, input().split())
    a.append(x)
    b.append(y)
    c.append(z)
print(N + 1)
print(M + 1)
for i in range(N):
    print(a[i] + 1)
    print(b[i] + 1)
    print(c[i] + 1)