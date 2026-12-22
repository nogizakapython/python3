N = int(input())
a, b, c, d = [], [], [], []
for i in range(N):
    w, x, y, z = map(int, input().split())
    a.append(w)
    b.append(x)
    c.append(y)
    d.append(z)
print(N + 1)
for i in range(N):
    print(a[i] + 1)
    print(b[i] + 1)
    print(c[i] + 1)
    print(d[i] + 1)