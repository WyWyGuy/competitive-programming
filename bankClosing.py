import heapq

num_customers, num_queues = map(int, input().split())

fronts = list(map(int, input().split()))
queue = []
for i in range(len(fronts)):
    queue.append((fronts[i], i+1))

heapq.heapify(queue)

while True:
    (wait, which_line) = heapq.heappop(queue)
    if wait == float("inf"):
        print("DONE", flush=True)
        break
    print(which_line, flush=True)
    given = input()
    if given == "DONE":
        heapq.heappush(queue, (float("inf"), which_line))
    else:
        heapq.heappush(queue,(int(given), which_line))
    