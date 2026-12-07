from datetime import date, timedelta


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


def joined_since(run_date_text, days):
    run_date = date.fromisoformat(run_date_text)
    earliest = run_date - timedelta(days=days)
    count = 0
    for line in subscriber_lines():
        joined_on = line.split(",")[4]
        joined_date = date.fromisoformat(joined_on)
        if joined_date >= earliest and joined_date <= run_date:
            count = count + 1
    return count


def bad_join_dates(lines):
    bad = []
    for index in range(len(lines)):
        joined_on = lines[index].split(",")[4]
        try:
            date.fromisoformat(joined_on)
        except ValueError:
            bad.append(index + 1)
    return bad


def next_send_date(run_date_text):
    run_date = date.fromisoformat(run_date_text)
    year = run_date.year
    month = run_date.month + 1
    if month == 13:
        month = 1
        year = year + 1
    for day in range(1, 8):
        candidate = date(year, month, day)
        if candidate.weekday() == 0:
            return candidate.isoformat()
