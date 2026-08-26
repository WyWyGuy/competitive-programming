probs = input().split()
N = int(probs[0])
g1 = float(probs[1])
p0 = float(probs[2])
p1 = float(probs[3])
p2 = float(probs[4])

bothPars = g1*g1
onePar = g1*(1-g1)
otherPar = onePar
neitherPar = (1-g1)*(1-g1)

# print(bothPars + onePar + otherPar + neitherPar) # Should be 1

finalGenG = 0
for i in range(N):
    nextGenG = ((bothPars*p2) + (onePar*p1) + (otherPar*p1) + (neitherPar*p0))
    bothPars = nextGenG*nextGenG
    onePar = nextGenG*(1-nextGenG)
    otherPar = onePar
    neitherPar = (1-nextGenG)*(1-nextGenG)
    finalGenG = nextGenG
print(finalGenG)