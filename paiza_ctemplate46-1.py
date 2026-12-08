X, Y, Z = map(int, input().split())
N = int(input())
a, b = [], []
for i in range(N):
    x, y = map(int, input().split())
    a.append(x)
    b.append(y)
print(X + 1)
print(Y + 1)
print(Z + 1)
print(N + 1)
for i in range(N):
    print(a[i] + 1)
    print(b[i] + 1)