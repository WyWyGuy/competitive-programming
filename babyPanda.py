n, m = input().split(" ")
days = int(n)
slimes = int(m)

binary = bin(slimes)

ones = binary.count("1")

print(ones)