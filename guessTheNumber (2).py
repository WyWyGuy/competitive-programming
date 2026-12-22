low = 0
high = 1001

while True:
    guess = low + int((high-low)/2)
    print(guess, flush=True)
    feedback = input()
    if feedback == "correct":
        break
    elif feedback == "higher":
        low = guess
    elif feedback == "lower":
        high = guess