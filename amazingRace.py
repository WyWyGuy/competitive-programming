from itertools import permutations

locations, total_time = map(int, input().split())
loc_info = {}
for i in range(locations):
    pi, ti, di = map(int, input().split())
    loc_info[i] = {"pi": pi, "ti": ti, "di": di}
distances = []
for _ in range(locations + 2):
    distances.append(list(map(int, input().split())))

#Info gathered, calculate possible paths:
max_points = 0
ideal_path = ()
possible_paths = []
for k in range(0, locations+1):
    for p in permutations(range(locations), k):
        possible_paths.append(p)

for path in possible_paths:
    points = 0
    time = 0
    cur_loc = locations
    for loc in path:
        distance = distances[cur_loc][loc]
        time += distance
        cur_loc = loc
        time += loc_info[cur_loc]["ti"]
        if (time <= loc_info[cur_loc]["di"]) or loc_info[cur_loc]["di"] == -1:
            points += loc_info[cur_loc]["pi"]
    distance = distances[cur_loc][locations + 1]
    time += distance
    if time > total_time:
        points = 0
    if points > max_points:
        max_points = points
        ideal_path = path
print(max_points)
ideal_path = list(ideal_path)
print(" ".join(str(x + 1) for x in ideal_path))



# Inputs:
"""
3 352
93 82 444
92 76 436
99 62 -1
0 70 66 71 97
76 0 87 66 74
62 90 0 60 94
60 68 68 0 69
83 78 83 73 0
"""

"""
5 696
96 88 532
99 70 519
96 66 637
90 92 592
95 94 -1
0 67 80 81 60 83 61
72 0 99 68 85 93 82
100 91 0 88 99 70 68
69 65 77 0 65 68 75
63 65 91 96 0 92 100
65 76 85 62 89 0 75
93 83 74 65 88 84 0
"""