n = int(input())
for _ in range(n):
    non = int(input())
    given = str(input())
    count = 0
    if given[0] != "R":
        count += 1
    prev = given[0]
    for i in range(1, len(given)):
        curr = given[i]
        if curr == prev:
            count += 1
        prev = curr
    print(count)