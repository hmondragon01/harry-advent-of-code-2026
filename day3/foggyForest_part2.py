# parse file into 2d array
grid = []
file = open('input.txt','r')
input_list = file.readlines()

for line in input_list:
    line = line.strip()
    row = list(line)
    grid.append(row)

grid_side_length = len(grid)

num_tree_squares = 0

# now parse through it for normal squares
for i in range(grid_side_length):
    for j in range(grid_side_length):

        # found a tree - count it as TL corner
        if grid[i][j] == '#':

            tree_square_side_length = 0

            while True:

                tree_square_side_length = tree_square_side_length + 1

                # get out if we are looking out of bounds
                if (i + tree_square_side_length >= grid_side_length) or (j + tree_square_side_length >= grid_side_length):
                    break

                # found TR corner
                if grid[i][j + tree_square_side_length] != '#':
                    continue

                # found BL corner
                if grid[i + tree_square_side_length][j] != '#':
                    continue

                # found BR corner
                if grid[i + tree_square_side_length][j + tree_square_side_length] != '#':
                    continue

                # if we got here this is a tree square
                num_tree_squares = num_tree_squares + 1

#   .#...
#   ....#
#   .....
#   #....
#   ...#.

# across = 3
# down = 1

# 1 move along, find he top
# 2 crawl 1 right and 1 donwn
# 3 apply same crawl vector from the place of the last tree
# 4 if u get all corners, that a rotated square

# now parse through it for rotated squares
for i in range(grid_side_length):
    for j in range(grid_side_length):

        # found a tree - count it as corner 1
        if grid[i][j] == '#':

            for across in range(1, grid_side_length):
                for down in range(1, grid_side_length):

                    # corner 2

                    pointer_x = j + across
                    pointer_y = i + down

                    if pointer_x < 0 or pointer_x >= grid_side_length or pointer_y < 0 or pointer_y >= grid_side_length:
                        continue
                    
                    if grid[pointer_y][pointer_x] != '#':
                        continue

                    # corner 3

                    pointer_x = pointer_x - down
                    pointer_y = pointer_y + across

                    if pointer_x < 0 or pointer_x >= grid_side_length or pointer_y < 0 or pointer_y >= grid_side_length:
                        continue
                    
                    if grid[pointer_y][pointer_x] != '#':
                        continue

                    # corner 4

                    pointer_x = pointer_x - across
                    pointer_y = pointer_y - down

                    if pointer_x < 0 or pointer_x >= grid_side_length or pointer_y < 0 or pointer_y >= grid_side_length:
                        continue
                    
                    if grid[pointer_y][pointer_x] != '#':
                        continue

                    # if we got here this is a tree square
                    num_tree_squares = num_tree_squares + 1

print(num_tree_squares)

file.close()
