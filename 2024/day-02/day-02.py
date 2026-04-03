def is_safe(report):
    increasing = all(report[i] < report[i + 1] for i in range(len(report) - 1))
    decreasing = all(report[i] > report[i + 1] for i in range(len(report) - 1))

    if not (increasing or decreasing):
        return False

    for i in range(len(report) - 1):
        diff = abs(report[i] - report[i + 1])
        if diff < 1 or diff > 3:
            return False

    return True


def is_safe_with_dampener(report):
    # try original first
    if is_safe(report):
        return True

    # try removing one level at a time
    for i in range(len(report)):
        modified = report[:i] + report[i + 1:]
        if is_safe(modified):
            return True

    return False


def main():
    reports = []

    with open("input.txt", "r") as f:
        for line in f:
            if not line.strip():
                continue
            reports.append(list(map(int, line.split())))

    safe_count = sum(is_safe_with_dampener(report) for report in reports)

    print("Safe Reports (Dampener):", safe_count)


if __name__ == "__main__":
    main()