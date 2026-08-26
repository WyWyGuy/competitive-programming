k = int(input())
to_analyze = []

def needs_investigating(heights):
    possible = False
    for me_idx in range(len(heights)):
        me = heights[me_idx]
        left = heights[:me_idx]
        right = heights[me_idx+1:]

        try:
            max_right = max(right)
        except:
            max_right = 0
        
        for left_idx in range(len(left)):
            if left[left_idx] > me and left[left_idx] < max_right:
                possible = True
    return possible

for i in range(k):
    n = int(input())
    heights = list(map(int, input().split()))
    if needs_investigating(heights):
        to_analyze.append(i+1)

print(len(to_analyze))
for i in range(len(to_analyze)):
    print(to_analyze[i])