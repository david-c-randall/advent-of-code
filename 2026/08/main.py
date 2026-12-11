FILE = "input.txt"

def main():
    print("=========Advent of Code Day 8=========")
    rules = read_file()
    seed, start, length_p = [x.split()[-1] for x in rules]
    start = int(start)
    length_p = int(length_p)
    total_length = start + length_p - 1

    copy = 1
    message = seed
    while(len(message) < total_length):
        # print(copy, message[copy-1:2*copy-1], message)
        add_to_message = message[copy-1:2*copy-1]
        message += add_to_message[::-1]
        copy += 1
    print(message[start-1:total_length])

def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data

main()