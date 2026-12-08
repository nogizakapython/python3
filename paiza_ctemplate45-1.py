N, D = map(int, input().split())
X, Y = map(int, input().split())
a, b = [], []
for i in range(N):
    x, y = map(int, input().split())
    a.append(x)
    b.append(y)
print(N + 1)
print(D + 1)
print(X + 1)
print(Y + 1)
for i in range(N):
    print(a[i] + 1)
    print(b[i] + 1)