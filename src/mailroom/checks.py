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
