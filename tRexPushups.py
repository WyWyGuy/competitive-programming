n = input()
input = input()
array = input.split()

num = 0
for i in range(len(array) - 1):
    if int(array[i]) - int(array[i+1]) >= 4:
        num += 1
    i += 1

print(num)