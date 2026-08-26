n = int(input())
for i in range(n):
    count, time = input().split()
    count = int(count)
    time = float(time)
    small = (count-1)/time*60
    med = count/time*60
    large = (count+1)/time*60
    print(small, med, large)