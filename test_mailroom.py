from mailroom import (
    bad_join_dates,
    check_subject,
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
