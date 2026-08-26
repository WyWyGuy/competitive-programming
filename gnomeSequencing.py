n = int(input())

print("Gnomes:")

for i in range(n):
    sequence = list(map(int, input().split()))
    if sequence[0] > sequence[1] and sequence[1] > sequence[2]:
        print("Ordered")
    elif sequence[0] < sequence[1] and sequence[1] < sequence[2]:
        print("Ordered")
    else:
        print("Unordered")