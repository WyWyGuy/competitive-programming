n = int(input())
fell = []
not_fell = []
for i in range(n):
    num, state = input().split()
    if state == "ja":
        fell.append(int(num))
    elif state == "nej":
        not_fell.append(int(num))

not_fell.sort()
print(not_fell[-1])