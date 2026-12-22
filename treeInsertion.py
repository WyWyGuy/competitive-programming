import math

class node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.children = 0
        self.parent = None

def calc_val(mine):
    if mine == None:
        return 1
    given = 0 if not mine.left else mine.left.children + 1
    return math.comb(mine.children, given) * calc_val(mine.left) * calc_val(mine.right)

while True:
    n = int(input())
    if n == 0:
        break
    inserts = list(map(int, input().split()))

    root = node(inserts[0])
    for i in range(1, len(inserts)): # Check the case when there is only 1 insert
        num = inserts[i]
        past = root
        curr = root
        while curr != None:
            if num < curr.value:
                past = curr
                curr = curr.left
                if curr == None:
                    past.left = node(num)
                    past.left.parent = past
                    curr = past
                    while curr != None:
                        curr.children += 1
                        curr = curr.parent
            else:
                past = curr
                curr = curr.right
                if curr == None:
                    past.right = node(num)
                    past.right.parent = past
                    curr = past
                    while curr != None:
                        curr.children += 1
                        curr = curr.parent

    print(calc_val(root))