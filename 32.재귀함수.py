#재귀함수
def factorial(n):
    if n == 1:
        return 1
    return n*factorial(n-1)
print(factorial(5)) #120

5*factorial(5-1)
4*factorial(4-1)
3*factorial(3-1)