n = int(input())

for i in range(n):
    input()
    c, e = map(int, input().split())
    c_list = list(map(int, input().split()))
    e_list = list(map(int, input().split()))
    e_sum = sum(e_list)
    c_sum = sum(c_list)
    e_avg = e_sum/e
    c_avg = c_sum/c
    count = 0
    for j in range(c):
        new_c_sum = c_sum - c_list[j]
        new_e_sum = e_sum + c_list[j]
        new_c_avg = new_c_sum / (c-1)
        new_e_avg = new_e_sum / (e+1)
        if (new_c_avg > c_avg) and (new_e_avg > e_avg):
            count += 1
    print(count)