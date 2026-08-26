num = int(input())
nums = list(map(int, input().split()))
uniques = set(nums)
print(len(nums) - len(uniques))