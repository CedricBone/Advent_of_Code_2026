
waypoint_pattern = ["r", "o", "y", "g", "b", "v"]
instructions = []
init_waypoint = "r"

with open("day_2_input.txt", "r", encoding="utf-8") as instruction_file:
    instructs = instruction_file.readline().strip()
    instructions = [instruct for instruct in instructs]

current_waypoint = init_waypoint
distance = 0

for instruction in instructions:
    cw_idx = waypoint_pattern.index(current_waypoint)
    i_id = waypoint_pattern.index(instruction)

    dist = 0

    if cw_idx == i_id:
        dist = 6
        distance += dist
    else:
        dist = i_id - cw_idx
        if dist > 0:
            distance += dist
        else:
            distance +=  dist + 6

    current_waypoint = instruction

print(f"The distance the robot would travel is {distance} units")

############################


current_waypoint = init_waypoint
robot_distance = 0

def calc_waypoint_dist(current_waypoint, next_waypoint):
    current_idx = waypoint_pattern.index(current_waypoint)
    next_idx = waypoint_pattern.index(next_waypoint)
    dist = current_idx - next_idx
    if dist <= 0:
        dist += 6
    return dist



while len(instructions) > 0:

    waypoint_dist = {}
    for waypoint in waypoint_pattern:
        waypoint_dist[waypoint] = calc_waypoint_dist(waypoint, current_waypoint)
    sorted_waypoints = sorted(waypoint_dist.items(), key = lambda item: item[1], reverse=True)

    if current_waypoint in instructions:
        robot_distance += sorted_waypoints[0][1]
        instructions.remove(current_waypoint)

    else:
        for waypoint in sorted_waypoints:
            if waypoint[0] in instructions:
                robot_distance += waypoint[1]
                current_waypoint = waypoint[0]
                instructions.remove(current_waypoint)
                break

print(f"The rearranged program caused the robot to travel {robot_distance} units")
        



