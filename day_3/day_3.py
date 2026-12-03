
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
            print(f"Checking lines {top_line_index} and {bottom_line_index} for squares.")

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