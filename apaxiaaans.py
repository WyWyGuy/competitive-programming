name = str(input())
i = 0
while i < len(name)-1:
    a = name[i]
    b = name[i+1]
    if a == b:
        name = name[:i] + name[i+1:]
        i -= 1
    i += 1

print(name)