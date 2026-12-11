FILE = "input.txt"
used_lines = set()
memo = {}
betweens = []
froms = []

def main():
    print("=========Advent of Code Day 7=========")
    instructions = read_file()
    for i in instructions:
        # Starting point of at
        words = i.split()
        if words[2] == "at":
            coords = [int(x) for x in words[-1].split(',')]
            memo[words[0]] = coords
            used_lines.add(i)

    print(len(memo))
    print("\\/")
    while True:
        l = len(memo)
        for i in instructions:
            words = i.split()
            if i in used_lines:
                continue
            # From lines
            if words[3] == "from":
                start = words[-1]
                end = words[0]
                offset = [int(x) for x in words[2].split(',')]
                froms.append({"from": start, "to": end, "offset": offset})
                if start in memo and end in memo: 
                    used_lines.add(i)
                    continue
                if start in memo:
                    coords = [sum(x) for x in zip(memo[start], offset)]
                    memo[end] = coords
                    used_lines.add(i)
                    continue
                if end in memo:
                    inv_offset = [-1 * int(x) for x in offset]
                    coords = [sum(x) for x in zip(memo[end], inv_offset)]
                    memo[start] = coords
                    used_lines.add(i)
                    continue
                for f in froms:
                    if start in f.values() and end not in f.values():
                        if start == f["to"]:
                            froms.append({"from": f["from"], "to": end, "offset": [sum(x) for x in zip(offset, f["offset"])]})
                        if start == f["from"]:
                            froms.append({"from": end, "to": f["to"], "offset": [x[1] - x[0] for x in zip(offset, f["offset"])]})
                        if end == f["from"]:
                            froms.append({"from": start, "to": f["to"], "offset": [-1 * sum(x) for x in zip(offset, f["offset"])]})
                        if end == f["to"]:
                            froms.append({"from": f["from"], "to": start, "offset": [x[0] - x[1] for x in zip(offset, f["offset"])]})
            # Literal death
            if words[2] == "between":
                middle = words[0]
                start = words[3]
                end = words[5]
                betweens.append({"middle": middle, "edges": [start, end]})
                if start in memo and middle in memo and end in memo:
                    used_lines.add(i)
                    continue
                # Two in memo
                if start in memo and end in memo:
                    coords = [int(sum(x)/2) for x in zip(memo[start], memo[end])]
                    memo[middle] = coords
                    continue
                if start in memo and middle in memo:
                    coords = [x[0] + 2 * (x[1] - x[0]) for x in zip(memo[start], memo[middle])]
                    memo[end] = coords
                    continue
                if middle in memo and end in memo:
                    coords = [x[0] + 2 * (x[1] - x[0]) for x in zip(memo[end], memo[middle])]
                    memo[start] = coords
                    continue
                # None in memo
                for b in betweens:
                    if start in b["edges"] and end in b["edges"] and b["middle"] in memo and middle not in memo:
                        memo[middle] = memo[b["middle"]]
                        used_lines.add(i)
                        continue
                    if middle in b["middle"] and end in b["edges"]:
                        for edge in b["edges"]:
                            if edge != end and edge in memo and start not in  memo:
                                memo[start] = memo[edge]
                                continue
                    if middle in b["middle"] and start in b["edges"]:
                        for edge in b["edges"]:
                            if edge != start and edge in memo and end not in memo:
                                memo[end] = memo[edge]
                                continue
                # One in memo using froms
                if start in memo:
                    for f in froms:
                        if middle == f["from"] and end == f["to"]:
                            print("from")
                            memo[middle] = [sum(x) for x in zip(start, f["offset"])]
                            memo[end] = [sum(x) for x in zip(middle, f["offset"])]
                            continue
                        if middle == f["to"] and end == f["from"]:
                            print("from")
                            inv_offset = [-1 * int(x) for x in f["offset"]]
                            memo[end] = [sum(x) for x in zip(start, inv_offset)]
                            memo[middle] = [sum(x) for x in zip(end, inv_offset)]
                            continue
                if end in memo:
                    for f in froms:
                        if middle == f["from"] and end == f["to"]:
                            print("from")
                            memo[middle] = [int(sum(x)/2) for x in zip(start, f["offset"])]
                            memo[start] = [sum(x) for x in zip(middle, f["offset"])]
                            continue
                        if middle == f["to"] and end == f["from"]:
                            print("from")
                            inv_offset = [-1 * int(x) for x in f["offset"]]
                            memo[start] = [sum(x) for x in zip(start, inv_offset)]
                            memo[middle] = [sum(x) for x in zip(end, inv_offset)]
                            continue

        print(len(memo))
        if "X" in memo or l == len(memo):
            break
        print("\\/")
            
    print("Total:", len(instructions))
    print("Memo:", len(memo))
    # print(memo)
    # print(froms)
    if "X" in memo:
        print(memo["X"])




def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data


main()