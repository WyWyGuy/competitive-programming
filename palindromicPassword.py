nums = int(input())

for i in range(nums):
    num = list(input())
    if num[0] == num[5] and num[1] == num[4] and num[2] == num[3]:
        print("".join(num))
        continue
    if num[2] != "9":
        num[3] = num[2]
        num[4] = num[1]
        num[5] = num[0]
        print("".join(num))
        continue
    if num[0] == "9" and num[1] == "9" and num[2] == "9":
        print("999999")
        continue

    num2 = num[3:]
    num2 = int("".join(num2))
    num1 = num[:3]
    num1 = int("".join(num1))
    
    num1extra = num1 + 1
    num1extra = list(str(num1extra))
    reversed = num1extra.copy()
    reversed.reverse()
    numextra = num1extra + reversed

    numReg = num.copy()
    numReg[3] = numReg[2]
    numReg[4] = numReg[1]
    numReg[5] = numReg[0]

    numInt = int("".join(num))
    numextra = int("".join(numextra))
    numReg = int("".join(numReg))
    if (abs(numInt - numextra) < abs(numInt - numReg)):
        finalNum = list(str(numextra))
        finalNum[3] = finalNum[2]
        finalNum[4] = finalNum[1]
        finalNum[5] = finalNum[0]
        print("".join(finalNum))
    else:
        finalNum = list(str(numReg))
        finalNum[3] = finalNum[2]
        finalNum[4] = finalNum[1]
        finalNum[5] = finalNum[0]
        print(int("".join(finalNum)))
    continue