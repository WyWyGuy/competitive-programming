n, X = map(int, input().split())
items = list(map(int, input().split()))
items.sort()

if len(items) == 1:
    print(1)
else:
    num = 1
    for i in range(len(items) - 1):
        item1 = items[i]
        item2 = items[i + 1]
        if item1 + item2 > X:
            break
        else:
            num += 1
    print(num)