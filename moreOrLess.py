while True:
    x, y = map(int, input().split())
    if x > y:
        print("More")
    elif y > x:
        print("Less")
    else:
        break