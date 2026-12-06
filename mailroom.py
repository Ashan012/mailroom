import sys
from datetime import date, timedelta


def read_lines():
    with open("data/subscribers.csv") as file:
        return file.readlines()


def read_issue_text(path):
    text = ""
    with open(path) as file:
        for line in file:
            text = text + line
    return text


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


def check_subject(issue_text):
    lines = issue_text.split("\n")
    if not lines[0].startswith("Subject:"):
        for line in lines:
            if line.startswith("Subject:"):
                return ["not first"]
        return ["missing"]
    subject = lines[0][len("Subject:"):].strip()
    if subject == "":
        return ["empty"]
    if len(subject) > 50:
        return ["too long"]
    return []


def check_preview(issue_text):
    for line in issue_text.split("\n"):
        if line.startswith("Preview:"):
            preview = line[len("Preview:"):].strip()
            if preview == "":
                return ["empty"]
            if len(preview) > 90:
                return ["too long"]
            return []
    return ["missing"]


def check_greeting(issue_text):
    if "{{first_name}}" in issue_text:
        return []
    return ["missing"]


def check_links(issue_text):
    link_count = len(issue_text.split("](https://")) - 1
    link_count = link_count + len(issue_text.split("](http://")) - 1
    if link_count == 0:
        return ["no link"]
    if link_count > 1:
        return ["too many links"]
    return []


def check_footer(issue_text):
    lines = issue_text.split("\n")
    last = len(lines) - 1
    while last >= 0 and lines[last].strip() == "":
        last = last - 1
    if last < 1:
        return ["missing"]
    before_last = lines[last - 1]
    last_line = lines[last]
    because_found = before_last.startswith("You're getting this because")
    unsubscribe_found = "Unsubscribe: {{unsubscribe_url}}" in last_line
    if because_found and unsubscribe_found:
        return []
    because_found = last_line.startswith("You're getting this because")
    unsubscribe_found = "Unsubscribe: {{unsubscribe_url}}" in before_last
    if because_found and unsubscribe_found:
        return ["wrong order"]
    has_because = False
    has_unsubscribe = False
    for line in lines:
        if line.startswith("You're getting this because"):
            has_because = True
        if "Unsubscribe: {{unsubscribe_url}}" in line:
            has_unsubscribe = True
    if has_because and has_unsubscribe:
        return ["not at end"]
    return ["missing"]


def check_issue(issue_text):
    problems = []
    for problem in check_subject(issue_text):
        problems.append("subject: " + problem)
    for problem in check_preview(issue_text):
        problems.append("preview: " + problem)
    for problem in check_greeting(issue_text):
        problems.append("greeting: " + problem)
    for problem in check_links(issue_text):
        problems.append("links: " + problem)
    for problem in check_footer(issue_text):
        problems.append("footer: " + problem)
    return problems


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


def flag_value(name):
    for index in range(len(sys.argv)):
        if sys.argv[index] == name:
            return sys.argv[index + 1]
    return None


if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    since_days = flag_value("--since-days")
    if since_days is None:
        print("total", total_subscribers())
        counts = count_by_group()
        for group in counts:
            print(group, counts[group])
    else:
        run_date_text = flag_value("--run-date")
        if run_date_text is None:
            run_date_text = date.today().isoformat()
        print(joined_since(run_date_text, int(since_days)))

if len(sys.argv) > 1 and sys.argv[1] == "check":
    issue_text = read_issue_text(sys.argv[2])
    problems = check_issue(issue_text)
    if len(problems) == 0:
        print("OK")
    else:
        for problem in problems:
            print(problem)
        sys.exit(1)

if len(sys.argv) > 1 and sys.argv[1] == "next-send":
    run_date_text = flag_value("--run-date")
    if run_date_text is None:
        run_date_text = date.today().isoformat()
    print(next_send_date(run_date_text))
