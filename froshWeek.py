num_tasks, num_quiet = map(int, input().split())
tasks = list(map(int, input().split()))
quiets = list(map(int, input().split()))

completed = 0

tasks.sort()
quiets.sort()

i = 0
j = 0

while i < num_tasks and j < num_quiet:
    if tasks[i] <= quiets[j]:
        completed += 1
        i += 1
        j += 1
    else:
        j += 1

print(completed)