FILE = "input.txt"
INITIAL_VALUE = 2026


def main():
    print("=========Advent of Code Day 11=========")
    instructions = read_file()
    acc = INITIAL_VALUE
    # acc = acc + -1560 if acc < -14537
    forward_index = forward_run(acc, instructions)
    print("Ending Location:", forward_index)
    number_of_indices = counting_run(acc, instructions)
    print("Number of Starting Locations:",
          number_of_indices[(INITIAL_VALUE, INITIAL_VALUE+1)])


def forward_run(acc, instructions):
    for i in instructions:
        # print(acc)
        # print(i)
        words = i.split(" ")
        operator = words[3]
        # print(operator)
        if len(words) > 5:
            comparitor = words[7]
            benchmark = int(words[-1])
            if comparitor == ">" and acc <= benchmark:
                continue
            if comparitor == "<" and acc >= benchmark:
                continue
        if operator == "-":
            acc = int(words[2]) - acc
            continue
        if operator == "+":
            acc += int(words[4])
        # print(acc)
    return acc


def counting_run(acc, instrutions):
    # Inclusive lower, exclusive upper like python ranges
    ranges = {(float("-inf"), float("inf")): 1}
    for i in instrutions:
        words = i.split(" ")
        operator = words[3]
        changer = int(words[4]) if operator == "+" else int(words[2])
        # Simple case
        if len(words) == 5:
            ranges = update_ranges(ranges, operator, changer)
            continue
        # Complex case
        comparitor = words[7]
        benchmark = int(words[-1])
        if comparitor == ">":
            new_ranges = {}
            # Split at benchmark
            for r in ranges:
                if r[0] <= benchmark and r[1] > benchmark + 1:
                    first = (r[0], benchmark + 1)
                    second = (benchmark + 1, r[1])
                    new_ranges = soft_set(new_ranges, first, ranges[r])
                    new_ranges = soft_set(new_ranges, second, ranges[r])
                else:
                    new_ranges = soft_set(new_ranges, r, ranges[r])
            ranges = new_ranges
            # Operate
            new_ranges = {}
            if operator == "+":
                for r in ranges:
                    if r[0] > benchmark:
                        new_ranges = soft_set(
                            new_ranges, add(r, changer), ranges[r])
                    else:
                        new_ranges = soft_set(new_ranges, r, ranges[r])
            if operator == "-":
                for r in ranges:
                    if r[0] > benchmark:
                        new_ranges = soft_set(
                            new_ranges, subtract(r, changer), ranges[r])
                    else:
                        new_ranges = soft_set(new_ranges, r, ranges[r])
            ranges = new_ranges
        if comparitor == "<":
            new_ranges = {}
            for r in ranges:
                if r[0] <= benchmark and r[1] > benchmark + 1:
                    first = (r[0], benchmark)
                    second = (benchmark, r[1])
                    new_ranges = soft_set(new_ranges, first, ranges[r])
                    new_ranges = soft_set(new_ranges, second, ranges[r])
                else:
                    new_ranges = soft_set(new_ranges, r, ranges[r])
            ranges = new_ranges
            new_ranges = {}
            if operator == "+":
                for r in ranges:
                    if r[1] <= benchmark:
                        new_ranges = soft_set(
                            new_ranges, add(r, changer), ranges[r])
                    else:
                        new_ranges = soft_set(new_ranges, r, ranges[r])
            if operator == "-":
                for r in ranges:
                    if r[1] <= benchmark:
                        new_ranges = soft_set(
                            new_ranges, subtract(r, changer), ranges[r])
                    else:
                        new_ranges = soft_set(new_ranges, r, ranges[r])
            ranges = new_ranges
        ranges = merge(ranges)
    return ranges


def merge(ranges):
    split_ranges = set()
    for r in ranges:
        split_ranges.add(r[0])
        split_ranges.add(r[1])
    split_ranges = sorted(list(split_ranges))
    merged_ranges = {}
    for i in range(len(split_ranges)-1):
        merged_ranges[(split_ranges[i], split_ranges[i+1])] = 0
    for mr in merged_ranges:
        total = 0
        for r in ranges:
            if mr[0] >= r[0] and mr[0] < r[1]:
                total += ranges[r]
        merged_ranges[mr] = total
    return merged_ranges


def soft_set(dict, key, value):
    try:
        dict[key] += value
    except KeyError:
        dict[key] = value
    return dict


def update_ranges(ranges, operator, changer):
    new_ranges = {}
    if operator == "+":
        for r in ranges:
            new_ranges = soft_set(new_ranges, add(r, changer), ranges[r])
        ranges = new_ranges
    if operator == "-":
        for r in ranges:
            new_ranges = soft_set(new_ranges, subtract(r, changer), ranges[r])
        ranges = new_ranges
    return new_ranges


def add(tuple, changer):
    return (changer + tuple[0], changer + tuple[1])


def subtract(tuple, changer):
    return (changer - tuple[1] + 1, changer - tuple[0] + 1)


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data


def test():
    print(add((0, 100), 50))
    print(subtract((0, 100), 100))


# test()
main()
