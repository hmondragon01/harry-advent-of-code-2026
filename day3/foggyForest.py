# parse file into 2d array
grid = []
file = open('input.txt','r')
input_list = file.readlines()

for line in input_list:
    line = line.strip()
    row = list(line)
    grid.append(row)

grid_side_length = len(grid)

# now parse through it
num_tree_squares = 0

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

print(num_tree_squares)

file.close()
