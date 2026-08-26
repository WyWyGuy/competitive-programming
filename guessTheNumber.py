upper = 1001
lower = 1
guess = 500
while True:
    print(guess, flush=True)
    answer = input()
    if answer == "higher":
        lower = guess
        guess += int(((upper-guess)/2))
    elif answer == "lower":
        upper = guess
        guess = int(((guess-lower)/2)+lower)
    else:
        guess = guess
        break
