def move_and_count(dial, direction, value):
    count = 0

    step = 1 if direction == "R" else -1

    for _ in range(value):
        dial = (dial + step) % 100

        if dial == 0:
            count += 1

    return dial, count


def main():
    with open("input.txt", "r") as f:
        instructions = f.read().strip().split("\n")

    dial = 50
    count_zero = 0

    for line in instructions:
        direction = line[0]
        value = int(line[1:])

        dial, hits = move_and_count(dial, direction, value)
        count_zero += hits

    print(count_zero)


if __name__ == "__main__":
    main()