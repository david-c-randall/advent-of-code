FILE = "input.txt"

def main():
    print("=========Advent of Code Day 8=========")
    rules = read_file()
    seed, start, length_p = [x.split()[-1] for x in rules]
    start = int(start) + 100000000000000
    length_p = int(length_p)
    total_length = start + length_p - 1

    # Shorten necessary length
    message = seed
    target_length = start
    safe_to_continue = True
    new_start = start
    direction = 1
    saved_length = total_length
    saved_direction = 1
    while(safe_to_continue):
        copy = 1
        m_length = len(message)
        while(m_length < target_length):
            if direction == -1 and target_length - length_p < m_length:
                safe_to_continue = False
                break
            m_length += copy
            copy += 1
        copy -= 1
        if not safe_to_continue:
            break
        # If target string would cross a length
        if target_length + length_p > m_length:
            break
        # Get ready for next loop
        saved_length = target_length
        new_start = copy + (m_length - target_length) - 1
        target_length = new_start
        direction *= -1

    # Make message long enough for new positions
    copy = 1
    message = seed
    while(len(message) < saved_length):
        # print(copy, message[copy-1:2*copy-1], message)
        add_to_message = message[copy-1:2*copy-1]
        message += add_to_message[::-1]
        copy += 1
        # print(message)

    print(message[new_start:new_start+(length_p*direction):direction])

def read_file():
    with open(FILE, 'r') as file:
        data = []
        for line in file.readlines():
            data.append(line.strip())
        return data

main()