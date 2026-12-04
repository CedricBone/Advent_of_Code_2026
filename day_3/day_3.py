
tree_map = []

with open("day_3_input.txt", "r", encoding="utf-8") as tree_map_file:
    for line in tree_map_file:
        tree_map.append(line.strip())

def is_square(submap):
    if (submap[0][0] == "#") and (submap[0][-1] == "#") and (submap[-1][0] == "#") and (submap[-1][-1] == "#"):
        return True
    else:
        return False

def find_squares(tree_map):
    square_count = 0
    tree_map_width = len(tree_map[0])
    for top_line_index in range(tree_map_width):
        for bottom_line_index in range(tree_map_width):

            if (top_line_index == bottom_line_index) or (top_line_index > bottom_line_index):
                continue
            tree_size = bottom_line_index - top_line_index + 1
            slider = tree_size
            while (slider <= tree_map_width):
                square_start = slider - tree_size
                if is_square([ tree_map[top_line_index][square_start:slider], tree_map[bottom_line_index][square_start:slider] ]):
                    square_count += 1
                slider += 1

    return square_count

print(f"There are {find_squares(tree_map)} squares in the map.")

##############

def count_squares(tree_map):

    trees = set()
    for line_idx, line in enumerate(tree_map):
        for tree_idx, tree  in enumerate(line):
            if tree == "#":
                trees.add((line_idx,tree_idx))
                
    count = 0
    for (row1, col1) in trees:
        for (row2, col2) in trees:
            if (row1, col1) == (row2, col2):
                continue
            dr, dc = row2 - row1, col2 - col1

            if (row1 - dc, col1 + dr) in trees and (row2 - dc, col2 + dr) in trees:
                count += 1
                
    return count // 4

print(f"There are {count_squares(tree_map)} afforestation protocols squares in the map.")