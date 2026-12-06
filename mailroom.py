import sys


def read_lines():
    with open("data/subscribers.csv") as file:
        return file.readlines()


def subscriber_lines():
    return read_lines()[1:]


def total_subscribers():
    return len(subscriber_lines())


def count_by_group():
    counts = {}
    for line in subscriber_lines():
        group = line.split(",")[3]
        if group in counts:
            counts[group] = counts[group] + 1
        else:
            counts[group] = 1
    return counts


if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    print("total", total_subscribers())
    counts = count_by_group()
    for group in counts:
        print(group, counts[group])
