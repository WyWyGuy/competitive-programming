n, a, b = map(int, input().split())

fizzes = 0
buzzes = 0
fizzbuzzes = 0

for i in range(1, n+1):
    if i % a == 0 and i % b == 0:
        fizzbuzzes += 1
    elif i % a == 0:
        fizzes += 1
    elif i % b == 0:
        buzzes += 1

print(fizzes, buzzes, fizzbuzzes)