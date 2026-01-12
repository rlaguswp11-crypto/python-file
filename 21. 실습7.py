#중첩 for 문
'''
for dan in range (2,5):
    print(f"{dan}단")
    for num in range(1,10):
        print(f"{dan} x {num}= {dan*num}")

n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print("*" * i)
    
n = int(input("몇 층 찍을까요? : "))
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * i)

n = int(input("몇 층 찍을까요? : "))
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))
'''

n = int(input("몇 층 찍을까요? : "))
for i in range(1, n+1):
    for j in range(i):
        print("*",end="")
    print()

for i in range(n, 0, -1):
    for j in range(n - i):
        print(" ", end="")
    for j in range(i):
        print("*",end="")
    print()


for i in range(1, n + 1):
    for j in range(n-i):
        print(" ",end="")
    print("*"*(2*i-1))

for i in range(n):
    for j in range(n):
        if i==j:
            print(" "* (n-j) + "*" * (j*2+1))

for i in range(2 * n - 1):
    for j in range(n):
        if i < n:
            if j == n - i - 1:
                print(" " * (n - i - 1) + "*" * (2 * i + 1))
        else:
            if j == i - n + 1:
                print(" " * (i - n + 1) + "*" * (2 * (2 * n - i - 2) + 1))
for i in range(1, n+1):
    for j in range(i):
        print("*", end="")
    print()