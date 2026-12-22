n = int(input())
types = []
for i in range(n):
    types.append(str(input()))

if len(types) > 1:
    print("blandad best")
else:
    print(types[0])