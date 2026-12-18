import itertools

# Generate all permutations of the numbers 1 to 16
permutations = list(itertools.permutations(range(1, 17)))

# Define a function to check if a 4x4 grid meets the conditions
def is_magic_square(grid):
    # Check rows, columns, and diagonals
    for i in range(4):
        if sum(grid[i][j] for j in range(4)) != 34:  # Check rows
            return False
        if sum(grid[j][i] for j in range(4)) != 34:  # Check columns
            return False
    if sum(grid[i][i] for i in range(4)) != 34:  # Check main diagonal
        return False
    if sum(grid[i][3 - i] for i in range(4)) != 34:  # Check secondary diagonal
        return False
    return True

# Find the first permutation that forms a magic square
for perm in permutations:
    grid = [list(perm[i:i + 4]) for i in range(0, 16, 4)]
    if is_magic_square(grid):
        # Print the magic square
        for row in grid:
            print(row)
        break
