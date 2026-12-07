def read_issue_text(path):
    text = ""
    with open(path) as file:
        for line in file:
            text = text + line
    return text
