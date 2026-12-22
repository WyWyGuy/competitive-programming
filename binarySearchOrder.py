import math

def binarySearch(low, high, depth):
    if high == low:
        while len(nums) <= depth:
            nums.append([])
        nums[depth].append(high)
        return
    
    middle = int(low + ((high-low)/2))
    while len(nums) <= depth:
        nums.append([])
    nums[depth].append(middle)
    
    binarySearch(low, middle, depth+1)
    binarySearch(middle + 1, high, depth+1)

nums = []

binarySearch(1, 1000, 1)

for i in range(len(nums)):
    print(*nums[i])
    print()