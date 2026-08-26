class TwoSAT:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for i in range(2 * n + 1)]
        self.rev_adj = [[] for i in range(2 * n + 1)]

    def add_clause(self, v1, v2):
        self.adj[-v1].append(v2)
        self.adj[-v2].append(v1)
        self.rev_adj[v2].append(-v1)
        self.rev_adj[v1].append(-v2)


    def dfs(self, v, vis, topsort):
        vis[v] = True
        for u in self.adj[v]:
            if not vis[u]:
                self.dfs(u, vis, topsort)
        topsort.append(v)


    def dfs_rev(self, v, vis, comp, c):
        comp[v] = c
        for u in self.rev_adj[v]:
            if comp[u] is None:
                self.dfs_rev(u, vis, comp, c)


    def solve(self):
        n = 2 * self.n + 1

        # find sccs (kosaraju's algorithm)
        topsort, vis = [], [False] * n
        for i in range(-self.n, self.n+1):
            if i != 0 and not vis[i]:
                self.dfs(i, vis, topsort)

        comp, c = [None] * n, 0
        for i in reversed(topsort):
            if i != 0 and comp[i] is None:
                self.dfs_rev(i, vis, comp, c)
                c += 1

        # check if ~x and x are in the same scc
        solution = [None] * (self.n + 1)
        for i in range(1, self.n+1):
            if comp[i] == comp[-i]:
                return None
            solution[i] = comp[i] > comp[-i]
        return solution

n, m = list(map(int, input().split()))

cheating = []

for i in range(m):
    a, b = list(map(str, input().split()))
    cheating.append([a, b])

couples = []
for i in range(n):
    couples.append([1, 1])

for i in range(len(cheating)):
    p1 = cheating[i][0]
    p2 = cheating[i][1]
    if p1[1] == "h":
        couples[int(p1[0])][0] = -1
    elif p1[1] == "w":
        couples[int(p1[0])][1] = -1
    if p2[1] == "h":
        couples[int(p2[0])][0] = -1
    elif p2[1] == "w":
        couples[int(p2[0])][1] = -1

sat = TwoSAT(m)

for i in range(m):
    sat.add_clause(-1*int(cheating[i][0][0]), -1*int(cheating[i][1][0]))


solution = sat.solve()

bride_side = []

for i in range(m):
    bride_side.append(cheating[i][0])
