# day 3

tree_grid = set()

f = open('day3test.txt','r')
row = 0
for x in f:
    x = x.strip()
    #print(x)

    for i in range(len(x)):
        if x[i] == '#':
            tree_grid.add((row, i))
    row += 1

#print(tree_grid)
#print(row)

num_squares = 0
for tree in tree_grid:
    (y,x) = tree
    for square_size in range(1, row - max(y,x)):
        if (y, x+square_size) in tree_grid:
            if (y+square_size, x+square_size) in tree_grid:
                if (y+square_size, x) in tree_grid:
                    num_squares += 1

print(num_squares)

# part 2
num_rotated_squares = 0
for tree in tree_grid:
    (y,x) = tree    # top point in rotated tree 
    for square_size_manh in range(2, row - min(y,x)):
        for horizontal in range(1, square_size_manh):
            vertical = square_size_manh - horizontal

            if (y + vertical, x + horizontal) in tree_grid:
                if (y + vertical + horizontal, x + horizontal - vertical) in tree_grid:
                    if (y + vertical + horizontal - vertical, x + horizontal - vertical - horizontal) in tree_grid:
                        num_rotated_squares += 1
            

print(num_squares + num_rotated_squares)





