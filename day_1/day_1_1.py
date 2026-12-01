
IDs = {}

with open("day_1_input.txt", "r", encoding="utf-8") as id_file:
    for id in id_file:
        content = int(id.strip())
        if content not in IDs.keys():
            IDs[content] = 1
        else:
            IDs[content] += 1

IDs = sorted(IDs.items(), key = lambda item: item[1], reverse=True)

ID0 =  IDs[0][0]
ID1 =  IDs[1][0]
ID2 =  IDs[2][0]

print(f"The three most common IDs are {ID0}, {ID1}, and {ID2}")
print(f"They multiply to {ID0 * ID1 * ID2}")

ID0 =  IDs[-1][0]
ID1 =  IDs[-2][0]
ID2 =  IDs[-3][0]

print(f"The three least common IDs are {ID0}, {ID1}, and {ID2}")
print(f"They multiply to {ID0 * ID1 * ID2}")