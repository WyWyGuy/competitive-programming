n, k = map(int, input().split())


f = lambda x,y: x+y           # operation over segment tree (must be associative)
id = 0              # identity value of operation (i.e. f(x,id) = x). For min, it's infinity

height = 20          # 2**height >= n must be true
sz = 1<<(height +1)
leaves_ind = sz//2  # offset for leaf node indices

tree = [id]*sz
# arr = [1,2,3,4,7,5]

# initialize leaf nodes
# for i in range(len(arr)):
#     tree[leaves_ind+i] = arr[i]

# update parent nodes
# for i in range(leaves_ind-1,-1,-1):
#     tree[i] = f(tree[2*i],tree[2*i+1])


# tree[i] has children tree[2*i], tree[2*i+1] and parent tree[i//2]

def update(node):
    """
    Updates the parent nodes of node when node is set to val

    node: node index to be updated (as given in arr)
    val: value to set node to
    """

    node += leaves_ind  # get corresponding leaf node
    curr_val = tree[node]
    if curr_val == 1:
        tree[node] = 0
    elif curr_val == 0:
        tree[node] = 1
    
    # update parents
    while node>0:
        node//=2
        tree[node] = f(tree[2*node],tree[2*node+1]) # use f on both child nodes to update parents

def query(l,r):
    """
    Queries the segment tree on the range [l,r] (inclusive).
    If f = min, returns the min over the range

    returns int: queried value
    """

    # update to corresponding leaves
    l+=leaves_ind
    r+=leaves_ind

    out = id
    while l<=r:
        # if l is right child
        if l%2==1:
            out = f(out, tree[l])
            l+=1
        
        # if r is left child
        if r%2==0:
            out = f(out, tree[r])
            r-=1

        # move to parents
        l//=2
        r//=2
    return out

for i in range(k):
    question = list(map(str, input().split()))
    if question[0] == "F":
        update(int(question[1]))
    elif question[0] == "C":
        print(query(int(question[1]), int(question[2])))