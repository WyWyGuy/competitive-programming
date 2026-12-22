n_rows, n_cols, z_rows, z_cols = map(int, input().split())
rows = []
for _ in range(n_rows):
    rows.append(str(input()))

for i in range(len(rows)):
    for l in range(z_rows):
        this_row = []
        for j in range(len(rows[i])):
            for k in range(z_cols):
                this_row.append(rows[i][j])
        print("".join(this_row))
