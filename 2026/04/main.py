FILE = "input.txt"

def main():
    print("=========Advent of Code Day 4=========")
    barcodes = read_file()
    long_barcode = ""
    for b in barcodes:
        long_barcode += b
    total = 0
    for barcode in barcodes:
        total += optimize_barcode(barcode)
    print("Total Instructions:", total)
    print("Long Instruction:", optimize_barcode(long_barcode))


def optimize_barcode(barcode):
    for pattern_length in range(1, len(barcode)+1):
        tracker = [None] * pattern_length
        for j in range(len(barcode) + 1):
            try:
                c = barcode[j]
                if c == "?":
                    continue
                if tracker[j % pattern_length] == None:
                    tracker[j % pattern_length] = c
                    continue
                if tracker[j % pattern_length] == c:
                    continue
                break
            except IndexError:
                return pattern_length
    return len(barcode)
    


def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data


main()