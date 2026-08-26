guess = 500000000
upper = 1000000000
lower = 0
while True:
    print("?", guess, flush=True)
    given = input()
    if given == "Too high!":
        upper = guess
        guess = (guess-lower)/2 + lower
    elif given == "Too low!":
        lower = guess
        guess += (upper-guess)/2
    else:
        break