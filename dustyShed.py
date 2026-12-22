from collections import defaultdict
import heapq

ids = defaultdict(int)

while True:
    try:
        id = int(input())
        ids[id] += 1
    except:
        break

top_3_keys = heapq.nlargest(3, ids, key=ids.get)

print(top_3_keys)

print(top_3_keys[0] * top_3_keys[1] * top_3_keys[2])