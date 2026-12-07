import sys
from datetime import date

from .checks import check_issue
from .issue import read_issue_text
from .subscribers import (
    count_by_group,
    joined_since,
    next_send_date,
    total_subscribers,
)


def flag_value(name):
    for index in range(len(sys.argv)):
        if sys.argv[index] == name:
            return sys.argv[index + 1]
    return None


def main():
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
