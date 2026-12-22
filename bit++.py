count = 0
n = int(input())
for _ in range(n):
    given = input()
    if "+" in given:
        count += 1
    elif "-" in given:
        count -= 1
print(count)