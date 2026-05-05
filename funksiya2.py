#Array1
n = int(input())
for i in range(1, n+1):
    print(2*i-1, end=" ")

#Array2
n = int(input())
val = 1
for _ in range(n):
    print(val, end=" ")
    val *= 2
#Array3
n, A, D = map(int, input().split())
for i in range(n):
    print(A + i*D, end=" ")
    
#Array4
n, A, D = map(float, input().split())
n = int(n)

val = A
for _ in range(n):
    print(val, end=" ")
    val *= D
    
#Array5
n = int(input())
a, b = 1, 1

if n >= 1:
    print(a, end=" ")
if n >= 2:
    print(b, end=" ")

for _ in range(2, n):
    c = a + b
    print(c, end=" ")
    a, b = b, c
    
#Array6
n, A, B = map(int, input().split())

arr = [0]*n
arr[0], arr[1] = A, B

for i in range(2, n):
    arr[i] = sum(arr[:i])
print(*arr)

#Array7
n = int(input())
a = list(map(int, input().split()))
print(*a[::-1])

#Array8
n = int(input())
a = list(map(int, input().split()))

odds = [x for x in a if x % 2 != 0]
print(*odds)
print(len(odds))

#Array9
n = int(input())
a = list(map(int, input().split()))
evens = [x for x in reversed(a) if x % 2 == 0]
print(*evens)
print(len(evens))

#Array10
n = int(input())
a = list(map(int, input().split()))
for x in a:
    if x % 2 == 0:
        print(x, end=" ")

for x in reversed(a):
    if x % 2 != 0:
        print(x, end=" ")

#Array11
n, k = map(int, input().split())
a = list(map(int, input().split()))
for i in range(k-1, n, k):
    print(a[i], end=" ")

#Array12
n = int(input())
a = list(map(int, input().split()))
print(*a[0::2])

#Array13
n = int(input())
a = list(map(int, input().split()))
print(*a[::-2])

#Array14
n = int(input())
a = list(map(int, input().split()))
print(*a[0::2], *a[1::2])

#Array15
n = int(input())
a = list(map(int, input().split()))
print(*a[1::2], *a[-2::-2])

#Array16
n = int(input())
a = list(map(int, input().split()))

i, j = 0, n-1
res = []

while i <= j:
    if i == j:
        res.append(a[i])
    else:
        res.append(a[i])
        res.append(a[j])
    i += 1
    j -= 1

print(*res)

#Array17  
    n = int(input())
a = list(map(int, input().split()))

i, j = 0, n-1
res = []

while i <= j:
    if i <= j:
        res.append(a[i]); i += 1
    if i <= j:
        res.append(a[i]); i += 1
    if i <= j:
        res.append(a[j]); j -= 1
    if i <= j:
        res.append(a[j]); j -= 1

print(*res)