import queue

n = int(input())

connections = dict()

for i in range(n):
    given = list(input().split())
    for j in range(1, len(given)):
        connections.setdefault(given[j], set())
        for k in range(1, len(given)):
            connections[given[j]].add(given[k])

q = int(input())
for i in range(q):
    pathFound = False
    visited = set()
    sender, recipient = input().split()
    search = queue.Queue()
    for each in connections[sender]:
        search.put(each)
    while True:
        try:
            next = search.get(False)
            if next in visited:
                continue
            elif next == recipient:
                pathFound = True
                break
            else:
                visited.add(next)
                for each in connections[next]:
                    if each not in visited:
                        search.put(each)
        except:
            break
    if pathFound:
        # algo
    else:
        print(-1)
    