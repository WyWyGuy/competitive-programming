bottles = int(input())
to_open = int(input())

if to_open >= bottles:
    print("impossible")
else:
    for i in range(to_open):
        print(f"open {i+1} using {bottles}")