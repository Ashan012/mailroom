from mailroom.checks import (
    check_footer,
    check_greeting,
    check_issue,
    check_links,
    check_preview,
    check_subject,
)
from mailroom.issue import read_issue_text
from mailroom.subscribers import (
    bad_join_dates,
    count_by_group,
    joined_since,
    next_send_date,
    subscriber_lines,
    total_subscribers,
)


def test_total_subscribers_is_24():
    assert total_subscribers() == 24


def test_count_by_group_tea_curious_is_8():
    assert count_by_group()["tea-curious"] == 8


def test_count_by_group_gift_buyers_is_8():
    assert count_by_group()["gift-buyers"] == 8


def test_count_by_group_daily_drinkers_is_8():
    assert count_by_group()["daily-drinkers"] == 8


def test_joined_since_30_days_from_2026_11_20_is_7():
    assert joined_since("2026-11-20", 30) == 7


def test_next_send_after_2026_11_20_is_2026_12_07():
    assert next_send_date("2026-11-20") == "2026-12-07"


def test_next_send_after_2026_12_07_is_2027_01_04():
    assert next_send_date("2026-12-07") == "2027-01-04"


def test_subscribers_csv_has_no_bad_join_dates():
    assert bad_join_dates(subscriber_lines()) == []


def test_bad_join_dates_flags_each_row_with_a_bad_joined_on():
    sample_lines = [
        "Ayesha,Khan,ayesha.khan@example.com,tea-curious,2026-02-30,waitlist form\n",
        "Tom,Becker,tom.becker@example.com,gift-buyers,2026-09-22,waitlist form\n",
    ]
    assert bad_join_dates(sample_lines) == [1]


def test_check_subject_the_steep_club_opens_monday_has_no_problems():
    assert check_subject("Subject: The Steep Club opens Monday\n") == []


def test_check_subject_50_characters_has_no_problems():
    assert check_subject("Subject: Your Steep Club box ships on Monday with new teas.\n") == []


def test_check_subject_51_characters_is_too_long():
    assert check_subject("Subject: Your Steep Club box ships on Monday with fresh teas\n") == [
        "too long"
    ]


def test_check_subject_empty_is_empty():
    assert check_subject("Subject: \n") == ["empty"]


def test_check_subject_only_spaces_is_empty():
    assert check_subject("Subject:     \n") == ["empty"]


def test_check_subject_missing_subject_line_is_missing():
    assert check_subject("Preview: Your monthly tea box\n") == ["missing"]


def test_issue_01_has_no_problems():
    assert check_issue(read_issue_text("issues/issue-01.md")) == []


def test_check_preview_91_characters_is_too_long():
    preview_text = "Your monthly tea box chosen by our blenders. Founding members get the first box free today."
    assert check_preview("Preview: " + preview_text + "\n") == ["too long"]


def test_check_greeting_without_first_name_is_missing():
    assert check_greeting("Hi,\n\nWelcome back to the Steep Club.\n") == ["missing"]


def test_check_links_two_links_is_too_many():
    text = (
        "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
        "[Read the blog](http://kettlebird.example/blog)\n"
    )
    assert check_links(text) == ["too many links"]


def test_check_issue_without_footer_and_greeting_has_two_problems():
    text = (
        "Subject: The Steep Club opens Monday\n"
        "Preview: Your monthly tea box.\n"
        "\n"
        "Hi,\n"
        "\n"
        "[Join The Steep Club](https://kettlebird.example/steep-club)\n"
    )
    assert check_issue(text) == ["greeting: missing", "footer: missing"]


def test_check_subject_on_the_second_line_is_not_first():
    assert check_subject("\nSubject: The Steep Club opens Monday\n") == ["not first"]


def test_check_subject_after_a_preview_line_is_not_first():
    assert check_subject(
        "Preview: Your monthly tea box\nSubject: The Steep Club opens Monday\n"
    ) == ["not first"]


def test_check_footer_as_the_last_two_lines_has_no_problems():
    text = (
        "Steep well,\n"
        "The Kettlebird Tea team\n"
        "You're getting this because you joined the Kettlebird Tea waitlist.\n"
        "Kettlebird Tea, Unsubscribe: {{unsubscribe_url}}\n"
    )
    assert check_footer(text) == []


def test_check_footer_with_a_trailing_blank_line_has_no_problems():
    text = (
        "You're getting this because you joined the Kettlebird Tea waitlist.\n"
        "Kettlebird Tea, Unsubscribe: {{unsubscribe_url}}\n"
        "\n"
    )
    assert check_footer(text) == []


def test_check_footer_before_another_line_is_not_at_end():
    text = (
        "You're getting this because you joined the Kettlebird Tea waitlist.\n"
        "Kettlebird Tea, Unsubscribe: {{unsubscribe_url}}\n"
        "P.S. See you on Monday.\n"
    )
    assert check_footer(text) == ["not at end"]


def test_check_footer_in_the_wrong_order_is_wrong_order():
    text = (
        "Kettlebird Tea, Unsubscribe: {{unsubscribe_url}}\n"
        "You're getting this because you joined the Kettlebird Tea waitlist.\n"
    )
    assert check_footer(text) == ["wrong order"]
