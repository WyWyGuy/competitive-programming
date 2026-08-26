n, m = map(int, input().split())
paths = []
for person in range(m):
    path = list(map(int, input().split()))
    paths.append(path)

def findMatching(master, testCase, j, k):
    if (j >= len(master)) or (k >= len(testCase)):
        return 0
    if master[j] == testCase[k]:
        return 1 + findMatching(master, testCase, j+1, k+1)
    else:
        try1 = findMatching(master, testCase, j, k+1)
        try2 = findMatching(master, testCase, j+1, k)
        if try1 > try2:
            return try1
        else:
            return try2

for i in range(1, len(paths)):
    max_length = findMatching(paths[0], paths[i], 0, 0)
    print(max_length)