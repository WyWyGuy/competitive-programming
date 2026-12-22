comp_num, command_num = map(int, input().split())
companies = list(map(int, input().split()))
city = {}
for i in range(1, comp_num + 1):
    city[i] = companies[i-1]

for _ in range(command_num):
    command_type, a, b = map(int, input().split())
    if command_type == 1:
        city[a] = b
    elif command_type == 2:
        print(abs(city[a] - city[b]))