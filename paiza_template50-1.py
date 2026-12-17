N = int(input())
a, b = [], []
for i in range(N):
    x, y = input().split()
    a.append(x)
    b.append(int(y))
print(N + 1)
for i in range(N):
    print(a[i])
    print(b[i] + 1)