from itertools import permutations

pattern = str(input())

lookup = dict()
lookup[1] = [-1, 1]
lookup[2] = [0, 1]
lookup[3] = [1, 1]
lookup[4] = [-1, 0]
lookup[5] = [0, 0]
lookup[6] = [1, 0]
lookup[7] = [-1, -1]
lookup[8] = [0, -1]
lookup[9] = [1, -1]


perms = permutations("123456789", 9)
valids = 0
while True:
    try:
        perm = next(perms)

        # if perm not valid, continue
        prev_direction = None
        for i in range(len(perm)-1):
            going_from = lookup[perm[i]]
            going_to = lookup[int(perm[i+1])]
            direction = (going_to[1] - going_from[1])/(going_to[0] - going_from[0])
            if prev_direction == None:
                prev_direction = direction
                continue
            # Determine if it is a right or left turn from the prev_direction
        valids += 1
    except:
        break

print(valids)