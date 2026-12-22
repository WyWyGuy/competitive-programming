n = int(input())
nums = list(map(int, input().split()))

sum = 0
length = 0

for num in nums:
    if num >= 0:
        sum += num
        length += 1

print(sum/length)