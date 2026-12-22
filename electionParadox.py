n = int(input())
nums = list(map(int, input().split()))
nums.sort()
nums.reverse()

count = 0
upper_half = int(len(nums)/2)
for i in range(upper_half):
    count += nums[i]
for i in range(upper_half, len(nums)):
    count += int(nums[i]/2)

print(count)