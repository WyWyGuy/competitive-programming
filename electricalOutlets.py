n = int(input())
for _ in range(n):
    nums = list(map(int, input().split()))
    print(sum(nums[1:]) - len(nums) + 2)