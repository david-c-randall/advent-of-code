FILE = "input.txt"


def main():
    print("=========Advent of Code Day 1=========")

    data = read_file()
    count = {}
    for datum in data:
        count[datum] = 1 if not datum in count else count[datum] + 1
    min = [(None, float('inf')), (float('inf')), (float('inf'))]
    max = [(None, 0), (None, 0), (None, 0)]
    for c in count:
        for i in range(len(min)):
            if count[c] < min[i][1]:
                min.insert(i, (c, count[c]))
                min.pop()
                break
    for c in count:
        for i in range(len(max)):
            if count[c] > max[i][1]:
                max.insert(i, (c, count[c]))
                max.pop()
                break

    min_product = 1
    max_product = 1
    for value in min:
        min_product *= value[0]
    for value in max:
        max_product *= value[0]

    print("Least common values:", min)
    print("Product of least common:", min_product)
    print("Most common values:", max)
    print("Product of most common:", max_product)


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(int(line.strip()))
    return data


main()
