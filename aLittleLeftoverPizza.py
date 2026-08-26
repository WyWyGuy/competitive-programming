n = int(input())
pizzas = {"S": 0, "M": 0, "L": 0}
for i in range(n):
    size, slices = input().split()
    slices = int(slices)
    pizzas[size] += slices

print((-1*(-1*pizzas["S"]//6)) + (-1*(-1*pizzas["M"]//8)) + (-1*(-1*pizzas["L"]//12)))