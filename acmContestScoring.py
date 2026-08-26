attempts = dict()
solve_time = dict()

while True:
    try:
        timestamp, problem, right = input().split()
        timestamp = int(timestamp)
        problem = str(problem)
        right = True if right == 'right' else False
        if not right:
            attempts[problem] = attempts.get(problem, 0) + 1
        else:
            solve_time[problem] = timestamp
    except:
        break

solved = len(solve_time)
time = sum(solve_time[problem] + 20 * attempts.get(problem, 0) for problem in solve_time)

print(solved, time)